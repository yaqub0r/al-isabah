import hashlib
import json
import subprocess
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_sabiqah_view as view
from public_boundary import sha256_file


class BiographyBindingTests(unittest.TestCase):
    def test_book_adoption_matches_the_full_book_closure(self):
        profile = view.parse_profile(view.PROFILE.read_bytes())
        closure_path = ROOT / "compliance/publication/issue-0100.release-closure.v1.json"
        closure = json.loads(closure_path.read_bytes())
        successor = view.ADOPTION.with_name("sabiqah-view.2ffee44d.json")
        for binding_path in (view.ADOPTION, successor):
            with self.subTest(binding=binding_path.name):
                binding = json.loads(binding_path.read_bytes())
                self.assertEqual(binding["source"]["commit"][:8], binding_path.name.split(".")[1])
                self.assertEqual(binding["scope"], "canonical-public-distribution")
                self.assertEqual(binding["source"]["repository"], profile["bookRepository"])
                self.assertEqual(binding["profileSha256"], sha256_file(view.PROFILE))
                for field in ("book", "view", "formatVersion", "profile"):
                    self.assertEqual(binding[field], profile[field])
                self.assertEqual(binding["releaseClosureSha256"], sha256_file(closure_path))
                self.assertEqual(binding["counts"]["entries"], closure["sourceUnitCoverage"]["uniqueSourceUnitIdCount"])
                self.assertEqual(binding["rightsMatrixId"], closure["rights"]["matrixId"])

    def test_profile_rejects_unpinned_revision_and_unsupported_interpretation(self):
        profile = json.loads(view.PROFILE.read_bytes())
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "profile.json"
            for update in ({"revision": "main"}, {"book": "another-book"}, {"profile": "unknown"}):
                with self.subTest(update=update):
                    path.write_text(json.dumps(profile | update), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        view.parse_profile(path.read_bytes())

    def test_pinned_schema_uses_the_committed_blob_and_requires_its_exact_bytes(self):
        fields = {"formatVersion": "1.1.0", "view": "biography", "profile": "review-corpus-5.0.0"}
        schema_bytes = json.dumps({"properties": {k: {"const": v} for k, v in fields.items()}}).encode()
        profile = {**fields, "revision": "a" * 40, "schemaSha256": hashlib.sha256(schema_bytes).hexdigest()}
        success = subprocess.CompletedProcess([], 0, stdout=schema_bytes, stderr=b"")
        with patch.object(view.subprocess, "run", return_value=success) as run:
            view.verify_pinned_schema(Path("reader"), profile)
            self.assertEqual(run.call_args.args[0][-1], f"{profile['revision']}:{view.SCHEMA_PATH}")
            with self.assertRaises(ValueError):
                view.verify_pinned_schema(Path("reader"), profile | {"schemaSha256": "0" * 64})
            with self.assertRaisesRegex(ValueError, "does not support"):
                view.verify_pinned_schema(Path("reader"), profile | {"view": "hadith"})
        missing = subprocess.CompletedProcess([], 128, stdout=b"", stderr=b"missing revision")
        with patch.object(view.subprocess, "run", return_value=missing):
            with self.assertRaises(ValueError):
                view.verify_pinned_schema(Path("reader"), profile)

    def test_refused_or_changed_distribution_has_no_view_binding(self):
        with tempfile.TemporaryDirectory() as temporary:
            distribution = Path(temporary)
            manifest = distribution / "manifest.json"
            manifest.write_bytes(b"{}")
            (distribution / "release-closure.json").write_bytes(b"{}")
            with patch.object(view, "validate_distribution", return_value=["release closure mismatch"]):
                with self.assertRaisesRegex(ValueError, "public-boundary errors"):
                    view.adoption_binding(distribution)

            def replace_manifest(_):
                manifest.write_bytes(b'{"changed": true}')
                return []

            with patch.object(view, "validate_distribution", side_effect=replace_manifest):
                with self.assertRaisesRegex(ValueError, "changed during validation"):
                    view.adoption_binding(distribution)


if __name__ == "__main__":
    unittest.main()
