import hashlib, json, pathlib, tempfile, unittest
import audit_public as a
class IntegrityTests(unittest.TestCase):
    def test_allowlist(self):
        for url in ["https://www.ilo.org/test","https://ec.europa.eu/test"]:
            self.assertTrue(a.allowed(url))
        for url in ["http://www.ilo.org","https://ilo.org.evil.invalid","https://user@ilo.org","https://ilo.org:8080","file:///tmp/test"]:
            self.assertFalse(a.allowed(url))
    def test_block(self):
        self.assertEqual(a.source("https://example.invalid")["status"],"BLOCKED")
    def test_manifest_tampering(self):
        with tempfile.TemporaryDirectory() as p:
            root=pathlib.Path(p)
            (root/"x").write_bytes(b"original")
            (root/"MANIFEST.json").write_text(json.dumps({"x":hashlib.sha256(b"original").hexdigest()}))
            self.assertEqual(a.verify(root),1)
            (root/"x").write_bytes(b"changed")
            with self.assertRaises(ValueError): a.verify(root)
    def test_bad_manifest_path(self):
        with tempfile.TemporaryDirectory() as p:
            root=pathlib.Path(p)
            (root/"MANIFEST.json").write_text(json.dumps({"../x":"0"}))
            with self.assertRaises(ValueError): a.verify(root)
    def test_offline_report(self):
        r=a.audit(False)
        h=r.pop("sha256")
        self.assertEqual(h,a.digest(a.canonical(r)))
        self.assertEqual(r["scientific_status"],"NO_AUTOMATIC_VERDICT")
        self.assertTrue(all(s["status"]=="NOT_CHECKED_OFFLINE" for s in r["sources"]))
if __name__=="__main__": unittest.main()
