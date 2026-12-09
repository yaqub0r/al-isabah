#!/usr/bin/env python3
"""Verify this book's separate view binding against its released distribution."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from public_boundary import sha256_bytes, sha256_file, summarize
from validate_public_distribution import validate as validate_distribution


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles/sabiqah-view-v1.json"
ADOPTION = ROOT / "compliance/publication/sabiqah-view.9dfb8cea.json"
SCHEMA_PATH = "docs/book-views/v1.1/manifest.schema.json"
PROFILE_FIELDS = {
    "specification": "yaqub0r/sabiqah",
    "book": "al-isabah",
    "bookRepository": "yaqub0r/al-isabah",
    "view": "biography",
    "formatVersion": "1.1.0",
    "profile": "review-corpus-5.0.0",
}


def parse_profile(contents: bytes) -> dict[str, str]:
    data = json.loads(contents)
    if (
        not isinstance(data, dict)
        or set(data) != set(PROFILE_FIELDS) | {"revision", "schemaSha256"}
        or any(data[key] != value for key, value in PROFILE_FIELDS.items())
        or not isinstance(data["revision"], str)
        or not re.fullmatch("[a-f0-9]{40}", data["revision"])
        or not isinstance(data["schemaSha256"], str)
        or not re.fullmatch("[a-f0-9]{64}", data["schemaSha256"])
    ):
        raise ValueError("Unsupported book viewing profile or specification pin")
    return data


def verify_pinned_schema(checkout: Path, profile: dict[str, str]) -> None:
    result = subprocess.run(
        ["git", "-C", str(checkout), "show", f"{profile['revision']}:{SCHEMA_PATH}"],
        capture_output=True, check=False,
    )
    if result.returncode or hashlib.sha256(result.stdout).hexdigest() != profile["schemaSha256"]:
        raise ValueError("The pinned Sabiqah revision and manifest schema are unavailable or inconsistent")
    properties = json.loads(result.stdout).get("properties", {})
    if any(properties.get(key, {}).get("const") != profile[key] for key in ("formatVersion", "view", "profile")):
        raise ValueError("The pinned schema does not support the book's declared profile")


def adoption_binding(
    distribution: Path, profile_path: Path = PROFILE, checkout: Path | None = None
) -> dict[str, Any]:
    profile_bytes = profile_path.read_bytes()
    profile = parse_profile(profile_bytes)
    if checkout:
        verify_pinned_schema(checkout, profile)
    manifest_path = distribution / "manifest.json"
    closure_path = distribution / "release-closure.json"
    manifest_bytes = manifest_path.read_bytes()
    closure_digest = sha256_file(closure_path)
    errors = validate_distribution(distribution)
    if errors:
        raise ValueError(summarize(errors))
    if manifest_path.read_bytes() != manifest_bytes or sha256_file(closure_path) != closure_digest:
        raise ValueError("The manifest or release closure changed during validation")
    manifest = json.loads(manifest_bytes)
    repository = "https://github.com/" + profile["bookRepository"]
    commit = manifest["repository"]["commit"]
    if manifest["repository"]["url"] != repository or manifest["work"]["id"] != "ibn-hajar-al-isabah":
        raise ValueError("Distribution belongs to another book")
    return {
        "schemaVersion": "1.0.0",
        "scope": "canonical-public-distribution",
        "book": profile["book"],
        "view": profile["view"],
        "formatVersion": profile["formatVersion"],
        "profile": profile["profile"],
        "profileSha256": sha256_bytes(profile_bytes),
        "source": {
            "repository": profile["bookRepository"],
            "commit": commit,
            "manifestSha256": sha256_bytes(manifest_bytes),
            "release": f"{repository}/releases/tag/public-working-{commit}",
            "releaseId": manifest["distributionId"],
        },
        "releaseClosureSha256": closure_digest,
        "counts": manifest["counts"],
        "rightsMatrixId": manifest["rights"]["matrixId"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("distribution", type=Path, help="Extracted immutable v2 distribution")
    parser.add_argument(
        "--propose", action="store_true",
        help="Print a binding for review instead of checking the accepted binding",
    )
    parser.add_argument("--binding", type=Path, default=ADOPTION, help="Expected binding")
    parser.add_argument("--sabiqah", type=Path, help="Verify the pinned schema in a local Sabiqah Git checkout")
    args = parser.parse_args()
    try:
        actual = adoption_binding(args.distribution, checkout=args.sabiqah)
        if args.propose:
            print(json.dumps(actual, indent=2, ensure_ascii=False))
        elif json.loads(args.binding.read_bytes()) != actual:
            raise ValueError("Viewing declaration differs from the verified book or distribution")
        else:
            print(f"Verified {actual['source']['releaseId']} with {actual['counts']['entries']} entries.")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
