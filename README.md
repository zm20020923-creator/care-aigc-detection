# CARE research code and evaluation data

Materials accompanying *CARE: Certified Adaptive Risk-Controlled Evolution for Continual AI-Generated Image Detection*.

This public snapshot contains the project's implementation, configurations, saved numerical evaluation results, statistical-test tables, sample manifests, and an exact-hash split-overlap audit. It was prepared on 2026-12-18.

## Downloads

| File | Contents |
| --- | --- |
| [CARE-source-v1.zip](CARE-source-v1.zip) | Python implementation, supporting scripts, configurations, and unit tests |
| [CARE-evaluation-data-v1.zip](CARE-evaluation-data-v1.zip) | Saved CARE CSV/JSON outputs, sample manifests, and the split-overlap audit |
| [results_external_blind12.csv](results_external_blind12.csv) | Original trajectory-level External Blind12 results |
| [results_omni32_commfor.csv](results_omni32_commfor.csv) | Original trajectory-level OmniFake-32 results |
| [results_omni32_rine.csv](results_omni32_rine.csv) | Original cross-backbone trajectory results |
| [summary_stage4.csv](summary_stage4.csv) | Means recalculated from the three trajectory tables |
| [split_overlap_audit.csv](split_overlap_audit.csv) | Exact SHA-256 matches between the External Blind12 and cross-development manifests |
| [RELEASE_CONTENTS.csv](RELEASE_CONTENTS.csv) | Per-file archive inventory and SHA-256 checksums |

## Check the downloaded release

Download the repository files into one directory and run:

```bash
python verify_release.py
```

The verification script uses the Python standard library. It validates file checksums, archive integrity, and archive-member hashes, then checks the published trajectory summaries.

## Run the algorithm tests

Extract both ZIP files into the same working directory, preserving their internal paths. Install the required packages and run:

```bash
python -m pip install -r requirements-care.txt
python -m pip install -e .
python -B -m unittest discover -s tests -p "test_care*.py" -v
```

All 11 tests matching that pattern passed on the preparation machine. They cover CARE optimization and threshold feasibility, certification, memory constraints, and baseline causality. The source archive includes the supporting tests that those files import.

Full image-benchmark reruns require the original datasets, pretrained backbones, and locally generated feature caches. Obtain these from the original providers using the preparation and encoding scripts. The original scripts preserve their development-time defaults. Review input paths and dataset settings before rebuilding feature caches.

## Interpretation and provenance

- The saved CSV files are copied byte-for-byte from the local experiment outputs. Metric fractions use the same units as their original CSV columns. Percentage-point displays require multiplication by 100.
- `saido_proxy` and `fleet_proxy` are shared-feature adaptations. The local `sime_linear` implementation also uses the shared frozen feature representation. These results describe the released implementations and protocol.
- `external_blind12` is the existing experiment identifier. The published manifests contain 279 External Blind12 rows with an exact SHA-256 match in `data/manifests/cross.jsonl`, including 111 rows labelled `holdout`. The audit reports manifest overlap. Whether a matching row was selected for training, querying, or tuning requires its corresponding execution trace. Independent-holdout claims require additional validation.
- Finite-sample certification depends on the independence and sampling assumptions implemented in the certification protocol. Cached trajectory tables alone provide empirical measurements.
- Original third-party images, pretrained weights, feature caches, environment folders, and local credentials remain outside this release. Dataset source information and sample identifiers are included in the manifests and preparation scripts.
- This snapshot has no project-wide software licence file. Third-party datasets and models retain their providers' licensing terms.

## Availability

Repository: https://github.com/zm20020923-creator/care-aigc-detection

The code archive and numerical evaluation-data archive are publicly downloadable from this repository. This release has a GitHub URL and file hashes. A dataset DOI has not been assigned.
