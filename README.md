# EEG-fNIRS视觉影像数据集 (Li et al., 2026)

English title of the accompanying study: *A Simultaneous EEG-fNIRS Dataset for Multi-class Visual Imagery Classification*.

This BIDS conversion contains simultaneous raw EEG and continuous-wave fNIRS from 23 participants performing visual imagery. Each participant completed four runs in one session. There are 184 recordings across both modalities. Each of the 92 runs has one BDF and one SNIRF recording.

## Source

Zhengshuang Li, [EEG-fNIRS视觉影像数据集](https://figshare.com/articles/dataset/EEG-fNIRS_Dataset_for_Visual_Imagery/30958199/4), Figshare v4, 2026. Dataset DOI https://doi.org/10.6084/m9.figshare.30958199.v4.

The Figshare record lists one creator, Zhengshuang Li. The author-year suffix refers to the study team. The accompanying study is [A Simultaneous EEG-fNIRS Dataset for Multi-class Visual Imagery Classification](https://doi.org/10.1038/s41597-026-08421-7).

The versioned DataCite record and the upstream README.txt specify [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We use those terms for this conversion despite the CC0 field in the source EEG metadata.

## Recording scope and conversion

The conversion used the raw runs in the 22 participant ZIP files and one participant 7z file with a hyphenated name. It copied 92 extensionless BioSemi recordings to BDF with anonymized headers and converted 92 optical CSV tables to SNIRF. The current tree excludes all source archives, the processed MATLAB and ICA files, source analysis scripts and template electrode coordinates. The conversion and quality checks are documented in the code directory. The 184 recording files are stored in git-annex. Retrieve their contents before opening them in an analysis tool.

- EEG was recorded at 1000 Hz with a BioSemi ActiveTwo. Each BDF file has 33 channels, including 32 EEG channels in microvolts and one Status trigger channel. The release specifies CPz as reference and Fpz as ground. The EEG sidecars follow the source run metadata for electrode placement (10-10 system). The Figshare README calls the layout 10-20. The channel names in the BDF files and channels tables identify the recorded electrodes. Large DC offsets can affect analyses of the raw EEG.
- Twelve of the 92 EEG files store the signal in steps larger than 1 microvolt. The step is 11.4 microvolts in `sub-01` runs 2 to 4 and `sub-03` run 4, 4.2 in `sub-04` run 4, and 1.0 to 1.2 in the other seven (`sub-02` runs 1 and 2, `sub-03` run 1, `sub-12` runs 1 to 4). The source recordings have the same steps for all but `sub-12`, whose source file was not checked. Small signals are poorly resolved in the files with the largest steps.
- EEG channel T7 of `sub-01` has no usable signal in runs 2 to 4 and is marked `bad` there.
- The Hitachi ETG-one sampled at 10 Hz. The source describes eight emitters and seven detectors. The 22 measurement pairs at two nominal wavelengths (695 and 830 nm) yield 44 channels per SNIRF file. The CSV export lacks a physical pair map. SNIRF uses 22 numbered source and detector placeholders each to preserve channel order. Coordinates are unavailable. Intensity units are unspecified. Nonpositive samples in 39 runs need attention before logarithmic conversion.
- The participant table contains one row per person. The source table combines age and hand in its header. The third and fourth fields give age and handedness respectively.

Optical quality checks flagged 25 additional channel entries across 12 runs. The channel tables mark these as bad and describe the observed signal pattern. The recordings retain all samples.

## Tasks and timing

Session 01 contains runs 1 through 4. Task VI means visual imagery. Each run has 30 cues, ten per image. The EEG trial labels A, cup and dog correspond to numeric values 1, 2 and 3. The optical trial labels use the numeric markers. Each modality has 2,760 event rows.

EEG events come from the source event tables and optical events from the Mark column. The conversion report records full alignment after a constant time shift in 62 run pairs, partial alignment in 26 and poor alignment in four. Check timing before combining modalities.

## Ethics

The [study article](https://doi.org/10.1038/s41597-026-08421-7) states

> This study was conducted in accordance with the Declaration of Helsinki and was approved by the Ethics Committee of Kunming University of Science and Technology (Approval No. KMUST-MEC-2023-029).

## Earlier revisions

The current tree has 985 tracked files, including 92 BDF and 92 SNIRF files. It contains no FIF files, native archives or QC images. The historical screening inventory counts 184 SNIRF and 92 FIF objects across revisions. Those totals include superseded or removed files. Earlier commits contain references to 46 archives of the source release (24 7z and 22 ZIP). The ZIP archives include the source EEG recordings. None of these archives is part of the current version. The three historical PNGs were generated during conversion from the CC BY 4.0 data. Visual and metadata review found channel counts, signal statistics and a channel variability heatmap with no names, faces or personal identifiers. They contain no third-party stimulus artwork.
