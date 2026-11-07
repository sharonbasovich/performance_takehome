"""Build the checked-in public example and exercise its verifier locally."""

import argparse
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from verify import ANSWER_LIMIT

HERE = Path(__file__).resolve().parent
MEMBERS = (
    "puzzle.md",
    "solution.json",
    "SOLUTION.md",
    "verify.py",
    "REPORT.md",
    "submission.json",
    "rehearse.py",
)
STATEMENT_LIMIT = 16 * 1024
BUNDLE_LIMIT = 256 * 1024


def build_bundle(payloads: dict[str, bytes]) -> bytes:
    if len(payloads["puzzle.md"]) > STATEMENT_LIMIT:
        raise ValueError("statement exceeds 16 KiB")
    if sum(map(len, payloads.values())) > BUNDLE_LIMIT:
        raise ValueError("expanded bundle exceeds 256 KiB")
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name in MEMBERS:
            archive.writestr(ZipInfo(name), payloads[name])
    bundle = buffer.getvalue()
    if len(bundle) > BUNDLE_LIMIT:
        raise ValueError("bundle ZIP exceeds 256 KiB")
    with ZipFile(io.BytesIO(bundle)) as archive:
        if archive.namelist() != list(MEMBERS) or archive.testzip() is not None:
            raise ValueError("bundle readback failed")
    return bundle


def check_verifier(verifier: Path, known_answer: bytes) -> dict[str, bool]:
    padded = b"[1,6]".ljust(ANSWER_LIMIT, b" ")
    cases = (
        ("known_answer", known_answer, True),
        ("different_pair", b"[5,2]", True),
        ("reversed_order", b"[6,1]", True),
        ("wrong_sum", b"[1,5]", False),
        ("boolean_value", b"[true,6]", False),
        ("malformed_json", b"[", False),
        ("at_answer_limit", padded, True),
        ("above_answer_limit", padded + b" ", False),
    )
    results = {}
    for name, answer, expected in cases:
        run = subprocess.run(
            [sys.executable, "-I", "-B", str(verifier)],
            input=answer,
            capture_output=True,
            timeout=2,
            check=True,
        )
        result = json.loads(run.stdout)
        if result.get("valid") is not expected or not isinstance(result.get("reason"), str):
            raise ValueError(f"unexpected verifier result for {name}")
        results[name] = result["valid"]
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, help="optional new ZIP path for the public example")
    args = parser.parse_args()

    payloads = {name: (HERE / name).read_bytes() for name in MEMBERS}
    bundle = build_bundle(payloads)
    with TemporaryDirectory() as directory, ZipFile(io.BytesIO(bundle)) as archive:
        verifier = Path(directory) / "verify.py"
        verifier.write_bytes(archive.read("verify.py"))
        cases = check_verifier(verifier, archive.read("solution.json"))
    if args.bundle:
        with args.bundle.open("xb") as output:
            output.write(bundle)
    print(
        json.dumps(
            {
                "status": "rehearsal-pass",
                "bundle_sha256": hashlib.sha256(bundle).hexdigest(),
                "bundle_bytes": len(bundle),
                "statement_sha256": hashlib.sha256(payloads["puzzle.md"]).hexdigest(),
                "statement_bytes": len(payloads["puzzle.md"]),
                "verifier_cases": cases,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
