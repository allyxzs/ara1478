import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cmb_lab.core import analyze, demo, grafico_svg, patch_stats, planck_shape, spectrum
from cmb_lab.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_peak_today(self):
        s = spectrum(2.725)
        self.assertAlmostEqual(s["peak_ghz"], 160.2, delta=0.5)
        self.assertAlmostEqual(s["peak_mm"], 1.87, delta=0.05)
    def test_recombination_hot(self):
        self.assertAlmostEqual(spectrum(2.725, 1089)["temp_at_z_k"], 2970.25, delta=1)
    def test_planck_peaks_near_wien(self):
        vals = [(f, planck_shape(f)) for f in range(20, 500, 5)]
        self.assertAlmostEqual(max(vals, key=lambda p: p[1])[0], 160, delta=10)
    def test_patch_stats(self):
        st = patch_stats(demo()["patches"])
        self.assertEqual(st["patches"], 8)
        self.assertEqual(st["hottest"], "dipole-apex")
        self.assertGreater(st["rms_uk"], 1000)
    def test_analyze_payloads(self):
        self.assertIn("peak_ghz", analyze({"temperature_k": 2.725, "redshift": 10}))
        self.assertIn("rms_uk", analyze({"patches": demo()["patches"]}))
    def test_bad_temp(self):
        with self.assertRaises(ValueError):
            spectrum(0)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("160.2 GHz", grafico_svg())

class I18n(unittest.TestCase):
    def test_three_dicts_same_keys(self):
        raw = re.search(r"/\*I18N\*/(.*)/\*/I18N\*/", PAGE, re.S).group(1)
        d = json.loads(raw)
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertGreaterEqual(len(d["en"]), 20)
    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                      "localStorage", "ara1478-lang", 'lang="en"'):
            self.assertIn(token, PAGE)
    def test_readmes_link_each_other(self):
        for fn in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = open(os.path.join(ROOT, fn), encoding="utf-8").read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
            self.assertIn("assets/demo.gif", text)

class Api(unittest.TestCase):
    def test_health_demo_analyze(self):
        from http.server import ThreadingHTTPServer
        from cmb_lab.server import make_handler
        srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler())
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            health = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1478", "porta": 14780})
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertIn("headline", d)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/analyze",
                data=b'{"temperature_k":2.725,"redshift":5}',
                headers={"Content-Type": "application/json"})
            out = json.load(urllib.request.urlopen(req))
            self.assertAlmostEqual(out["temp_at_z_k"], 16.35, delta=0.01)
            html = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn("Cosmic Microwave Background Lab", html)
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
