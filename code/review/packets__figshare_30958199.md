# Review packet: figshare_30958199

- cid: figshare:30958199 | family: table | census format: generic:csv; generic:mat | device: unknown | licence: CC-BY-4.0 | census hours 22.51 | census participants 23
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_30958199/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc1fc6c232/scripts/fnirs_bids (commit fc1fc6c232)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc1fc6c232/scripts/fnirs_bids/configs/figshare_30958199.json

## Gate report
```json
{
 "id": "figshare_30958199",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 2140,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 1932,
   "warning:JSON_KEY_RECOMMENDED": 208
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 92,
  "ok": 92,
  "data_exact": 92,
  "n_times_ok": 92,
  "time_equal": 92,
  "mne_ok": 92
 },
 "events": {
  "expected": 2760,
  "tsv": 2760,
  "src_stim_rows": 2760,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 420,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 420,
 "bytes": 303428307,
 "subjects": 23,
 "hours": 22.457,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 92, 'duplicates_by_fingerprint': 0}; selected 92; ok 92; fail 0; subjects 23 (census measured 23); hours 22.457; subject rules {'bids': 92}
- errors: 0
- first and last recordings (of 92):
  - {"bids": "sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-1_nirs.snirf", "n_times_src": 8684, "n_times_out": 8684, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 30, "events_tsv": 30, "events_from": "reader_stim", "fs": 10.0, "duration_s": 868.4, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1'))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-2_nirs.snirf", "n_times_src": 8694, "n_times_out": 8694, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 30, "events_tsv": 30, "events_from": "reader_stim", "fs": 10.0, "duration_s": 869.4, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1'))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-3_nirs.snirf", "n_times_src": 8524, "n_times_out": 8524, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 30, "events_tsv": 30, "events_from": "reader_stim", "fs": 10.0, "duration_s": 852.4, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1'))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-23/ses-01/nirs/sub-23_ses-01_task-VI_run-3_nirs.snirf", "n_times_src": 8675, "n_times_out": 8675, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 30, "events_tsv": 30, "events_from": "reader_stim", "fs": 10.0, "duration_s": 867.5, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1'))"], "types": {"NIRSCWAMPLITUDE": 44}}
  - {"bids": "sub-23/ses-01/nirs/sub-23_ses-01_task-VI_run-4_nirs.snirf", "n_times_src": 8602, "n_times_out": 8602, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 30, "events_tsv": 30, "events_from": "reader_stim", "fs": 10.0, "duration_s": 860.2, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1'))"], "types": {"NIRSCWAMPLITUDE": 44}}
- aggregates over recordings: {'data_exact': 92, 'time_equal': 92, 'mne_ok': 92, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 92, 'events_from_reader_stim': 92}

## Tree (top level + first subject; tree total 420 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- sub-19
- sub-20

## dataset_description.json
```
{
  "Name": "EEG-fNIRS Dataset for Visual Imagery (fNIRS part)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Li Zhengshaung",
    "Liu Yao",
    "Gao Jing'ao",
    "Huang Kaixin",
    "Wang fan",
    "Zhao Lei",
    "Li Tianwen",
    "Fu Yunfa"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.30958199.v4",
    "https://figshare.com/articles/dataset/EEG-fNIRS_Dataset_for_Visual_Imagery/30958199"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "fc1fc6c232",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.30958199.v4",
      "URL": "https://figshare.com/articles/dataset/EEG-fNIRS_Dataset_for_Visual_Imagery/30958199"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id	sex	age      hand	age
sub-01	M	25	25
sub-02	M	21	21
sub-03	M	21	21
sub-04	M	21	21
sub-05	M	21	21
sub-06	M	21	21
sub-07	M	21	21
sub-08	M	19	19
sub-09	M	19	19
sub-10	M	20	20
sub-11	M	20	20
sub-12	M	20	20
sub-13	M	23	23
sub-14	M	23	23
sub-15	M	23	23
sub-16	M	23	23
sub-17	M	23	23
sub-18	M	23	23
sub-19	M	23	23
sub-20	M	23	23
sub-21	M	23	23
sub-22	M	24	24
sub-23	M	24	24

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "sex": {
    "Description": "sex of the participant",
    "Levels": {
      "M": "male"
    }
  },
  "age      hand": {
    "Description": "age      hand as given in the source per-subject table or folder layout"
  },
  "age": {
    "Description": "age of the participant",
    "Units": "years"
  }
}

```
## README
```
# EEG-fNIRS Dataset for Visual Imagery (fNIRS part)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

数据集描述 该数据集包含23名参与者的脑电图和fNIRS数据。该任务是视觉意象，参与者需想象三种不同的图像：狗、杯子和字母“A”。实验过程中，参与者被要求对每张展示的图像进行视觉意象反应。 ###EEG 设备：使用BioSemi ActiveTwo系统收集脑电图数据。 电极配置：根据国际10-20系统放置了32个电极。电极的位置和名称如下： [...]

## Source

- Repository: figshare (figshare:30958199)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.30958199.v4
- URL: https://figshare.com/articles/dataset/EEG-fNIRS_Dataset_for_Visual_Imagery/30958199
- Authors (from the source dataset description; the repository account list differs): Li Zhengshaung; Liu Yao; Gao Jing'ao; Huang Kaixin; Wang fan; Zhao Lei; Li Tianwen; Fu Yunfa
- Publication year: 2026
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Contents of this copy

- Recordings converted: 92 of 92 selected (table files in the release); subjects: 23; total duration: 22.457 h.
- fNIRS recording files found by the census, by format: {'table': 92}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'mat': 92, 'fif': 92, '': 92, 'csv': 92, 'py': 6}. They stay available from the source repository.
- Tasks (BIDS task labels): VI.
- Signal type: raw CW light intensity of the Hitachi export (SNIRF dataType 1; nominal wavelengths 695/830 nm, 'Wave[nm]'); signal unit not stated (n/a). The census value 'units: V; uV' comes from the release's EEG sidecars and does not apply to the fNIRS files.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 4048}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 23 converted subjects. Columns sex, age      hand, age come from the source participants.tsv or the recording file headers (23 subjects).
- The source participants.tsv header joins 'age' and 'hand' with spaces while rows carry four fields; handedness (4th field) is not carried over.

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Hitachi ETG continuous-mode CSV export (header block, 'Data' line, then 'Probe1' sample-index column and CH<k>(<wavelength>) raw-intensity columns, 22 channels x 2 wavelengths, Wave[nm] 695/830).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 92 of 92 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: signal table without a probe layout: source/detector indices are the table channel numbers; time = sample index / 10.0 Hz (file header 'Sampling Period[s],0.1' (census fs_src 'header: Sampling Period[s],0.1')).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (d) montage / 10-10 names only.

## Events

- 2760 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Condition labels found by the census (in the release files; not necessarily in events.tsv): 1; 3; 2; A; dog; cup.

## Known gaps

- no associated paper identified.
- skiprows 40 counted on the inspected header block (Header ... Exception Ch, 6 blank lines, 'Data'); a file with a different header length fails loudly (no CH columns selected).
- per-channel measured wavelengths (e.g. 700.6-704.6 / 826.5-827.3 nm) are mapped to the nominal 695/830 nm stated in 'Wave[nm]'.
- signal unit not stated -> n/a; trailing Hitachi columns Mark (-> events, non-zero codes), Time (clock string), BodyMovement, RemovalMark, PreScan; only Mark is used (column names read from the run-1 file of sub-21, the inspection row was truncated).
- the sub<N>.7z/<n>.mat files are EEG (EEGLAB struct, 32 channels) and are excluded; header Name/ID fields are not copied.
- the release's own dataset_description.json states License CC0 while the figshare record states CC-BY-4.0; the repository licence is used.
- probe holder 'Mode: 3x5' (source fnirs.json); no optode coordinates are provided.


```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-1_nirs.json
```
{
  "TaskName": "VI",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 44,
  "NIRSSourceOptodeCount": 22,
  "NIRSDetectorOptodeCount": 22,
  "RecordingDuration": 868.4,
  "RecordingType": "continuous"
}

```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 695	NIRSCWAMPLITUDE	S1	D1	695.0	n/a	good
S1_D1 830	NIRSCWAMPLITUDE	S1	D1	830.0	n/a	good
S2_D2 695	NIRSCWAMPLITUDE	S2	D2	695.0	n/a	good
S2_D2 830	NIRSCWAMPLITUDE	S2	D2	830.0	n/a	good
S3_D3 695	NIRSCWAMPLITUDE	S3	D3	695.0	n/a	good
S3_D3 830	NIRSCWAMPLITUDE	S3	D3	830.0	n/a	good
S4_D4 695	NIRSCWAMPLITUDE	S4	D4	695.0	n/a	good
S4_D4 830	NIRSCWAMPLITUDE	S4	D4	830.0	n/a	good
S5_D5 695	NIRSCWAMPLITUDE	S5	D5	695.0	n/a	good
S5_D5 830	NIRSCWAMPLITUDE	S5	D5	830.0	n/a	good
S6_D6 695	NIRSCWAMPLITUDE	S6	D6	695.0	n/a	good
S6_D6 830	NIRSCWAMPLITUDE	S6	D6	830.0	n/a	good
S7_D7 695	NIRSCWAMPLITUDE	S7	D7	695.0	n/a	good
S7_D7 830	NIRSCWAMPLITUDE	S7	D7	830.0	n/a	good
S8_D8 695	NIRSCWAMPLITUDE	S8	D8	695.0	n/a	good
S8_D8 830	NIRSCWAMPLITUDE	S8	D8	830.0	n/a	good
S9_D9 695	NIRSCWAMPLITUDE	S9	D9	695.0	n/a	good
S9_D9 830	NIRSCWAMPLITUDE	S9	D9	830.0	n/a	good
S10_D10 695	NIRSCWAMPLITUDE	S10	D10	695.0	n/a	good
S10_D10 830	NIRSCWAMPLITUDE	S10	D10	830.0	n/a	good
S11_D11 695	NIRSCWAMPLITUDE	S11	D11	695.0	n/a	good
S11_D11 830	NIRSCWAMPLITUDE	S11	D11	830.0	n/a	good
S12_D12 695	NIRSCWAMPLITUDE	S12	D12	695.0	n/a	good
S12_D12 830	NIRSCWAMPLITUDE	S12	D12	830.0	n/a	good
S13_D13 695	NIRSCWAMPLITUDE	S13	D13	695.0	n/a	good
S13_D13 830	NIRSCWAMPLITUDE	S13	D13	830.0	n/a	good
S14_D14 695	NIRSCWAMPLITUDE	S14	D14	695.0	n/a	good
S14_D14 830	NIRSCWAMPLITUDE	S14	D14	830.0	n/a	good
S15_D15 695	NIRSCWAMPLITUDE	S15	D15	695.0	n/a	good
S15_D15 830	NIRSCWAMPLITUDE	S15	D15
```
## sample sub-01/ses-01/nirs/sub-01_ses-01_task-VI_run-1_events.tsv
```
onset	duration	trial_type	value
45.3	n/a	2	1.0
72.3	n/a	3	1.0
99.3	n/a	1	1.0
126.3	n/a	2	1.0
153.3	n/a	1	1.0
180.3	n/a	3	1.0
207.3	n/a	2	1.0
234.3	n/a	3	1.0
261.3	n/a	1	1.0
288.3	n/a	2	1.0
315.3	n/a	3	1.0
342.3	n/a	1	1.0
369.3	n/a	3	1.0
396.3	n/a	1	1.0
423.3	n/a	2	1.0
450.3	n/a	1	1.0
477.3	n/a	3	1.0
504.3	n/a	2	1.0
531.3	n/a	1	1.0
558.3	n/a	2	1.0
585.3	n/a	3	1.0
612.3	n/a	2	1.0
639.2	n/a	3	1.0
666.3	n/a	1	1.0
693.2	n/a	3	1.0
720.2	n/a	2	1.0
747.2	n/a	1	1.0
774.2	n/a	3	1.0
801.2	n/a	2	1.0
828.2	n/a	1	1.0

```
## sample sub-01/ses-01/nirs/sub-01_ses-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a
D9	detector	n/a	n/a	n/a	n/a	n/a	n/a
D10	detector	n/a	n/a	n/a	n/a	n/a	n/a
D11	detector	n/a	n/a	n/a	n/a	n/a	n/a
D12	detector	n/a	n/a	n/a	n/a	n/a	n/a
D13	detector	n/a	n/a	n/a	n/a	n/a	n/a
D14	detector	n/a	n/a	n/a	n/a	n/a	n/a
D15	detector	n/a	n/a	n/a	n/a	n/a	n/a
D16	detector	n/a	n/a	n/a	n/a	n/a	n/a
D17	detector	n/a	n/a	n/a	n/a	n/a	n/a
D18	detector	n/a	n/a	n/a	n/a	n/a	n/a
D19	detector	n/a	n/a	n/a	n/a	n/a	
```
## sample sub-01/ses-01/nirs/sub-01_ses-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
