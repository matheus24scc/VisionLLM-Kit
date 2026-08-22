import argparse, json, os
from visionllm_kit import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="VisionLLM-Kit", description="Gerencia dataset (imagem,prompt) p/ LLM de visao.")
    p.add_argument("dataset", help="arquivo JSON do dataset")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("image"); a.add_argument("prompt")
    v = sub.add_parser("validate"); v.add_argument("--root", default=".")
    e = sub.add_parser("export"); e.add_argument("jsonl")
    args = p.parse_args(argv)
    ds = {}
    if os.path.exists(args.dataset):
        ds = json.load(open(args.dataset))
    if args.cmd == "add":
        core.add_pair(ds, args.image, args.prompt)
        json.dump(ds, open(args.dataset, "w"), ensure_ascii=False, indent=2)
        print("par adicionado; total=", len(ds.get("pairs", [])))
    elif args.cmd == "validate":
        bad = core.validate(ds, args.root)
        print("problemas:", bad if bad else "nenhum")
    else:
        n = core.export_jsonl(ds, args.jsonl)
        print("exportado %d pares -> %s" % (n, args.jsonl))
    return 0
