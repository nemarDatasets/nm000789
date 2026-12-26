# Figshare v4 acquisition checks

The [release README](https://doi.org/10.6084/m9.figshare.30958199.v4) describes 23 participants, BioSemi ActiveTwo and ETG-one. The 92 BDF headers include one Status channel in addition to 32 electrodes. EEG reference and ground come from the release documentation.

The source describes eight light sources and seven detectors. Each optical export has 22 channel numbers and two wavelengths per channel. The SNIRF source and detector indices identify measurement pairs only. Do not infer physical optode coordinates from these indices.

The companion JSON records the counts, dataset citation and [study](https://doi.org/10.1038/s41597-026-08421-7) approval separately.

## EEG placement

The Figshare v4 README describes the international 10-20 system. The four original EEG run sidecars in the hyphenated participant 7z archive specify the 10-10 system, CPz reference and Fpz ground. The BIDS sidecars follow these run-level fields. The README names the acquisition system, while the source JSON separately identifies the electrode manufacturer.
