VERIFY: RESOLVED
Verifier: lane 7 code A, 2026-11-05T07:02Z. STATE gated_ok (fb-l7a-a1-0638), snapshot fc1fc6c232 (commit fc1fc6c). Tree R6/work/figshare_30958199/bids; dataset_text.py builds the table-reader sentence from the written channel types; config signal_type.
P1-1 RESOLVED README line 34 now "Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged" (no HbO/HbR sentence; channel types NIRSCWAMPLITUDE); line 24 "Signal type: raw CW light intensity ... The census value 'units: V; uV' comes from the release's EEG sidecars and does not apply to the fNIRS files." Gate 92/92, events 2760 = 2760.

--- previous ---
VERIFY: UNRESOLVED
STATE gated_ok (snapshot 4fbe0fae11), but the P1 README text fix (NEEDS_CODE) is not in the converter.
P1-1 UNRESOLVED R6/work/figshare_30958199/bids/README line 34 still says "Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR/HbT; BIDS types NIRSCWHBO/NIRSCWHBR ...)" while channels.tsv types are all NIRSCWAMPLITUDE (README line 25: {'NIRSCWAMPLITUDE': 4048}); line 24 still carries the census "units: V; uV" taken from the release's EEG sidecars. Fix (converter, dataset_text.py table-reader conversion sentence ~l.362-371): build the sentence from the written channel types (raw CW amplitude, dataType 1, wavelengths 695/830 when only NIRSCWAMPLITUDE), and drop or qualify the census `units` line (~l.308) when it comes from non-fNIRS sidecars; then reconvert.
Subject labels: sub-01..sub-23, numeric, not name-like (OK).
