"""nm000789 / figshare_30958199 (Li et al. 2026, EEG-fNIRS visual imagery): the per-subject archives sub-<nn>.zip (and
sub-12.7z) hold a BIDS-like tree sub-<nn>/ses-01/{eeg,fnirs}/. The EEG data files sub-<nn>_ses-01_task-VI_run-<k>_eeg carry no
extension; they are BioSemi BDF files (magic bytes 0xFF 'BIOSEMI', 24-bit, Status channel). They are copied as BDF with the
deposit's labels (sourcedata/subject_map.tsv; session 01, task VI, run <k> as in the fNIRS files); the BDF header is anonymised
(its patient field holds identification in the release) by the deposit's date policy.
Events: the release's EEG events.tsv (onset, duration, image type) become the annotations of the copy; their sample positions
are checked against the BDF Status-channel triggers. The release's eeg.json/channels.tsv are not copied (mne-bids writes the
sidecars from the BDF); reference, ground, placement and power-line frequency are taken from the release README/eeg.json.
The sub<nn>.7z EEGLAB .mat files and the *-ica.fif files of the release are processed derivatives and are not added.
"""
from __future__ import annotations

import csv
import io
import os
import re
import zipfile

import numpy as np

from .common import eeg_item, summarise, sync_details, sync_sentence, units_sentence, write_deposit_report

RX = re.compile(r'^sub-(\d+)/ses-(\d+)/eeg/sub-\d+_ses-\d+_task-VI_run-(\d+)_eeg$')
SIDECAR = {'EEGReference': 'CPz', 'EEGGround': 'Fpz', 'PowerLineFrequency': 50, 'EEGPlacementScheme': '10-10 system',
           'Manufacturer': 'BioSemi', 'ManufacturersModelName': 'ActiveTwo'}


def _members(path):
    """{member name: reader()} for a .zip or .7z archive."""
    if path.endswith('.zip'):
        zf = zipfile.ZipFile(path)
        return {i.filename: (lambda n=i.filename: zf.read(n)) for i in zf.infolist() if not i.is_dir()}, None
    import py7zr
    with py7zr.SevenZipFile(path) as z:
        names = [n for n in z.getnames()]
    return {n: None for n in names}, path


def _extract_7z(path, names, out):
    import py7zr
    with py7zr.SevenZipFile(path) as z:
        z.extract(path=out, targets=list(names))


def convert(ctx):
    import mne
    mne.set_log_level('ERROR')
    xdir = os.path.join(ctx.scratch, 'x')
    os.makedirs(xdir, exist_ok=True)
    archives = sorted(f for f in os.listdir(ctx.release) if re.fullmatch(r'sub-\d+\.(zip|7z)', f))
    checks, n_src = [], 0
    for a in archives:
        members, sevenz = _members(os.path.join(ctx.release, a))
        eegs = sorted(n for n in members if RX.match(n))
        if sevenz:
            want = set(eegs) | {n[:-len('_eeg')] + '_events.tsv' for n in eegs}
            _extract_7z(sevenz, [n for n in members if n in want], xdir)
        for n in eegs:
            n_src += 1
            code, ses, run = RX.match(n).groups()
            sub = ctx.submap.get(code)
            if sub is None or not any(x['sub'] == sub and x['ses'] == ses and x['run'] == run and x['task'] == 'VI'
                                      for x in ctx.runs):
                ctx.report['skipped'].append({'source': f'{a}!{n}', 'reason': 'no fNIRS run with these labels in the deposit'})
                continue
            evn = n[:-len('_eeg')] + '_events.tsv'
            p = os.path.join(xdir, f'sub-{code}_run-{run}.bdf')
            if sevenz:
                os.replace(os.path.join(xdir, n), p)
                ev_txt = open(os.path.join(xdir, evn), encoding='utf-8-sig').read()
            else:
                open(p, 'wb').write(members[n]())
                ev_txt = members[evn]().decode('utf-8-sig')
            if open(p, 'rb').read(8) != b'\xffBIOSEMI':
                raise ValueError(f'{a}!{n}: not a BioSemi BDF file')
            rows = list(csv.DictReader(io.StringIO(ev_txt), delimiter='\t'))
            raw = mne.io.read_raw_bdf(p, preload=False, verbose=False)
            on = np.array([float(r['onset']) for r in rows])
            raw.set_annotations(mne.Annotations(on, [float(r['duration']) for r in rows], [r['type'] for r in rows]))
            st = mne.find_events(raw, stim_channel='Status', shortest_event=1, verbose=False)
            lat = np.array([int(float(r['latency'])) for r in rows]) if rows and 'latency' in rows[0] else np.round(on * raw.info['sfreq'])
            ok = len(st) == len(rows) and bool(np.all(np.abs(st[:, 0] - raw.first_samp - lat) <= 2))
            checks.append({'sub': sub, 'run': run, 'events': len(rows), 'status_triggers': int(len(st)), 'equal': ok})
            eeg_item(ctx, raw, sub, 'VI', ses=ses, run=run, source=f'{a}!{n}', copy_of=p, sidecar=SIDECAR)
            os.remove(p)
    ctx.report['source_files'] = n_src
    ctx.report['events_vs_status'] = checks
    have = {(i['sub'], i['ses'], i['run']) for i in ctx.report['items']}
    missing = [f"sub-{r['sub']} run-{r['run']}" for r in ctx.runs if (r['sub'], r['ses'], r['run']) not in have]
    ctx.report['nirs_runs_without_eeg'] = missing
    s = summarise(ctx)
    ctx.report['summary'] = s
    write_deposit_report(ctx, 'EEG', {'events_vs_status': checks})
    eq = sum(1 for c in checks if c['equal'])
    section = f"""## EEG (added to this copy)

- The per-subject archives of the release hold the EEG of every fNIRS run (sub-<nn>/ses-01/eeg/, data files without a file extension). They are BioSemi BDF files (BioSemi ActiveTwo per the release README; 24-bit, with the Status trigger channel). The {s['n']} recordings ({s['subjects']} subjects; {len(ctx.runs) - len(missing)} of the {len(ctx.runs)} fNIRS runs of this copy have their EEG{(', not found for: ' + ', '.join(missing)) if missing else ''}) were copied under sub-*/ses-01/eeg/ as BDF with the labels of the fNIRS files. Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz.
- The BDF data records are the release's bytes (checked for all {s['copies_equal']} files). The BDF header was anonymised (patient and recording fields 'X', start date by the convention of this copy): the release header holds identification fields.
- Channels (counts over all recordings): {s['types']} (Status = trigger channel). EEGReference CPz, EEGGround Fpz, 10-10 placement and 50 Hz power line as stated by the release README and eeg.json. {units_sentence(s, 'the BDF headers and the release README')}
- Events: the release's EEG events.tsv (image cue: cup, dog, A; 10 s), written as events.tsv by mne-bids (trial_type = image, value 1 = A, 2 = cup, 3 = dog as in the release). Their sample positions equal the Status-channel triggers in {eq} of {len(checks)} recordings. Sync with the fNIRS run (EEG cue onsets against the fNIRS marks, one constant offset per run, tolerance 0.1 s or 1.5 fNIRS samples, whichever is larger): {sync_sentence(s)}. {sync_details(ctx)} Per-run numbers are in code/modalities/eeg_report.json.
- Not added: the release's sub<nn>.7z EEGLAB .mat files and *-ica.fif files (processed derivatives), and the release's electrodes.tsv (template positions without a coordinate system).
"""
    replace = [('- the sub<N>.7z/<n>.mat files are EEG (EEGLAB struct, 32 channels) and are excluded; header Name/ID fields are not copied.',
                "- the sub<N>.7z/<n>.mat files are EEG (EEGLAB struct, 32 channels) and are excluded; header Name/ID fields are "
                "not copied. The raw EEG (BDF) of every fNIRS run is included (section 'EEG (added to this copy)').")]
    changes = (f"- Added EEG: {s['n']} BioSemi BDF recordings ({s['subjects']} subjects, one per fNIRS run) under sub-*/ses-01/eeg/, "
               "copied from the per-subject archives with anonymised BDF headers; events from the release's EEG events.tsv "
               "(checked against the Status triggers); code/modalities/ (converter and per-run report); README section "
               "'EEG (added to this copy)'; dataset_description GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says EEG and fNIRS
