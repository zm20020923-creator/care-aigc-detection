"""Verify this downloaded release using the Python standard library."""
from pathlib import Path
import csv
import hashlib
import math
import statistics
import zipfile

root = Path(__file__).resolve().parent
for line in (root / "CHECKSUMS.sha256").read_text().splitlines():
    expected, filename = line.split("  ", 1)
    actual = hashlib.sha256((root / filename).read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"Checksum mismatch: {filename}")
with (root / "RELEASE_CONTENTS.csv").open(encoding="utf-8", newline="") as handle:
    entries = list(csv.DictReader(handle))
for name in sorted({row["archive"] for row in entries}):
    with zipfile.ZipFile(root / name) as archive:
        if archive.testzip() is not None:
            raise SystemExit(f"Corrupt archive: {name}")
        for row in [r for r in entries if r["archive"] == name]:
            content = archive.read(row["path"])
            if len(content) != int(row["bytes"]) or hashlib.sha256(content).hexdigest() != row["sha256"]:
                raise SystemExit(f"Archive entry mismatch: {row['path']}")
with (root / "summary_stage4.csv").open(encoding="utf-8", newline="") as handle:
    summary = list(csv.DictReader(handle))
for stream in sorted({r["stream"] for r in summary}):
    with (root / f"results_{stream}.csv").open(encoding="utf-8", newline="") as handle:
        records = list(csv.DictReader(handle))
    for row in [r for r in summary if r["stream"] == stream]:
        subset = [r for r in records if r["method"] == row["method"]]
        assert len(subset) == int(row["n_trajectories"])
        for metric in row:
            if metric in {"stream", "method", "n_trajectories"} or row[metric] == "":
                continue
            value = statistics.fmean(float(r[metric]) for r in subset if r.get(metric) not in {None, ""})
            assert math.isclose(value, float(row[metric]), rel_tol=1e-12, abs_tol=1e-12), (stream, row["method"], metric)
print(f"PASS: release hashes, {len(entries)} archive entries, and {len(summary)} summary rows verified.")
