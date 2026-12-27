"""Check file integrity and reproduce the 19 paper packages. Python 3.9+, stdlib."""
import argparse, hashlib, sys, zipfile, subprocess, tempfile, json, os
from pathlib import Path

root = Path(__file__).resolve().parent
def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def hashes(file, directory):
    lines = (root / file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        expected, name = line.split("  ", 1)
        path = directory / name
        if not path.resolve().is_relative_to(directory.resolve()) or digest(path) != expected:
            raise ValueError(f"Checksum mismatch for {name}")
    print(f"SHA-256 OK for {len(lines)} files in {directory.name}", flush=True)

def check(path):
    stem = path.name.removesuffix("-sources.zip")
    with tempfile.TemporaryDirectory(prefix="green12-") as tmp:
        with zipfile.ZipFile(path) as archive:
            for item in archive.infolist():
                parts = Path(item.filename).parts
                if len(parts)!=2 or parts[0]!=stem or parts[1] in (".",".."):
                    raise ValueError(item.filename)
            if archive.testzip() is not None:
                raise ValueError(path.name)
            archive.extractall(tmp)
        folder = Path(tmp) / stem
        result = subprocess.check_output([sys.executable, "-B", "verify.py"], cwd=folder, timeout=900)
        if (folder / "expected.txt").is_file():
            if result != (folder / "expected.txt").read_bytes():
                raise ValueError(f"Output differs in {stem}")
        elif not (stem=="Green12" and b"All four finite checks passed." in result):
            raise ValueError(stem)
        return {"package":stem, "status":"passed", "stdout_sha256":hashlib.sha256(result).hexdigest(),
                "source_sha256":digest(path)}

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--papers", action="store_true", help="Run the bundled verification programs")
    parser.add_argument("--assets", type=Path, help="Directory with every release volume")
    parser.add_argument("--report", type=Path, help="Write JSON output of --papers")
    args=parser.parse_args()
    if sys.version_info < (3,9) or not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        sys.exit("Use Python 3.9+ with assertions enabled.")
    hashes("SHA256SUMS",root)
    if args.assets:
        hashes("ASSETS.sha256",args.assets)
    if args.papers:
        packages = sorted((root/"papers").glob("*-sources.zip"))
        if len(packages) != 19:
            sys.exit("Expected 19 source packages.")
        reports=[]
        for package in packages:
            reports.append(check(package))
            print("PASS",package.name,flush=True)
        if args.report:
            args.report.write_text(json.dumps(reports,indent=2)+"\n", encoding="utf-8")
        print("All 19 packages passed their finite checks.")

