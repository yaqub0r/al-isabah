"""Prepare the issue 103 material-specific release candidate from a pinned public ZIP."""
import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_COMMIT = "9dfb8cea613329917ea9c932baaaef0bb842e966"
SOURCE_HASH = "b87c2e09f76fbeb666100d8a7ef973715b8928ac4e0e3f677ca72cb563ecbe69"
NOTICE = ROOT / "docs/issue-103-successor-notice.md"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def material_terms(prior):
    return {
        "medievalArabicWording": "public-domain",
        "projectOwnedEnglishTranslation": {
            "license": "CC-BY-4.0",
            "url": "https://creativecommons.org/licenses/by/4.0/",
            "credit": "Al-Isabah project",
            "fields": ["english", "title.english", "precedingMaterial[].english",
                       "precedingMaterial[].heading.english"],
            "sourceOrdinalRange": [1, 12303],
        },
        "thirdPartyEditorialAndDatabaseRights": "no additional grant",
        "upstreamTranscriptionNotice": prior["authorities"][0]["license"],
    }


def prepare(source, destination):
    archive = source.read_bytes()
    if digest(archive) != SOURCE_HASH:
        raise ValueError("Source ZIP differs from the published distribution")
    with zipfile.ZipFile(io.BytesIO(archive)) as base:
        prior = json.loads(base.read("manifest.json"))
        records = [
            json.loads(line)
            for name in sorted(base.namelist()) if name.startswith("records/")
            for line in base.read(name).splitlines()
        ]
    if prior["repository"]["commit"] != SOURCE_COMMIT or [
        row["sourceOrdinal"] for row in records
    ] != list(range(1, 12304)):
        raise ValueError("Unexpected source release or entry inventory")
    notice = NOTICE.read_bytes().replace(b"\r\n", b"\n")
    book_file = "book/al-isabah-public-distribution-" + SOURCE_COMMIT + ".zip"
    manifest = {
        "candidateId": "al-isabah-english-cc-by-4.0-issue-103-rc2",
        "status": "prepared-for-review",
        "predecessor": prior["distributionId"],
        "sourceCommit": SOURCE_COMMIT,
        "counts": prior["counts"],
        "sourceAuthority": prior["authorities"],
        "materialTerms": material_terms(prior),
        "lineage": {"remediatedProjectEnglish": [1, 1537],
                    "independentlyAuthoredProjectEnglish": [1538, 12303]},
        "files": {book_file: SOURCE_HASH, "NOTICE.md": digest(notice)},
    }
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    payload = {book_file: archive, "NOTICE.md": notice, "manifest.json": manifest_bytes}
    built = io.BytesIO()
    with zipfile.ZipFile(built, "w") as out:
        for name, data in sorted(payload.items()):
            out.writestr(zipfile.ZipInfo(name), data)
    candidate = built.getvalue()
    with zipfile.ZipFile(io.BytesIO(candidate)) as check:
        if check.testzip() or any(check.read(key) != value for key, value in payload.items()):
            raise ValueError("Candidate readback failed")
    with destination.open("xb") as output:
        output.write(candidate)
    print(f"{len(records)} entries; SHA-256 {digest(candidate)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.source, args.destination)
