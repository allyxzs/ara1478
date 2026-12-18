"""CLI: demo | analyze <file.json> | grafico [path] | serve | --version"""
import json, sys
from .core import analyze, demo, grafico_svg

VERSION = "ara1478 1.0.0"

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    args = [x for x in args if not x.startswith("--lang")]
    cmd = args[0] if args else "demo"
    if cmd == "--version":
        print(VERSION); return 0
    if cmd == "demo":
        print(json.dumps(demo(), indent=2)); return 0
    if cmd == "analyze":
        with open(args[1], encoding="utf-8") as f:
            print(json.dumps(analyze(json.load(f)), indent=2))
        return 0
    if cmd == "grafico":
        path = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print(path); return 0
    if cmd == "serve":
        from .server import serve
        serve(); return 0
    print(__doc__); return 2
