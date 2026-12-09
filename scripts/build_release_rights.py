"""Bind a published edition's approved reader notice to the verified book archive."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

from prepare_rights_successor import NOTICE, SOURCE_COMMIT, digest, material_terms

# All non-manifest files of the issued predecessor, including records and reviews.
APPROVED_PAYLOAD = "cda9b7a0393e89e206ec7fff7ab2a9496d65eafb327ad4cbcc4d6e57dacc668d"


def bind(archive, commit, destination):
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("Expected a full release commit")
    with zipfile.ZipFile(archive) as book:
        manifest_bytes = book.read("manifest.json")
        manifest = json.loads(manifest_bytes)
        names = book.namelist()
        if len(names) != len(set(names)):
            raise ValueError("Duplicate archive member")
        inventory = {name: digest(book.read(name)) for name in names if name != "manifest.json"}
    fingerprint = digest(json.dumps(inventory, sort_keys=True, separators=(",", ":")).encode())
    if fingerprint != APPROVED_PAYLOAD:
        raise ValueError("Book content changed; review the scope of the translation grant")
    if manifest["distributionId"] != f"al-isabah-public-working-{commit[:12]}" or manifest["repository"]["commit"] != commit:
        raise ValueError("Archive belongs to a different edition")
    notice = NOTICE.read_bytes().replace(b"\r\n", b"\n")
    with archive.open("rb") as file:
        archive_digest = hashlib.file_digest(file, "sha256").hexdigest()
    decision = {
        "schemaVersion": "1.0", "releaseTag": f"public-working-{commit}",
        "distributionId": manifest["distributionId"], "archiveSha256": archive_digest,
        "distributionManifestSha256": digest(manifest_bytes), "sourceCommit": commit,
        "predecessorCommit": SOURCE_COMMIT, "noticeSha256": digest(notice),
        "materialTerms": material_terms(manifest), "sourceAuthority": manifest["authorities"],
    }
    (destination / "NOTICE.md").write_bytes(notice)
    (destination / "material-rights.v1.json").write_bytes(
        (json.dumps(decision, ensure_ascii=False, indent=2) + "\n").encode()
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("commit")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    bind(args.archive, args.commit, args.destination)
