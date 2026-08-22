import json, os

def add_pair(dataset, image, prompt):
    dataset.setdefault("pairs", []).append({"image": image, "prompt": prompt})
    return dataset

def validate(dataset, root="."):
    bad = []
    for p in dataset.get("pairs", []):
        if not p.get("prompt"):
            bad.append(("sem prompt", p))
        img = p.get("image", "")
        if root and not os.path.exists(os.path.join(root, img)):
            bad.append(("imagem ausente", img))
    return bad

def export_jsonl(dataset, path):
    with open(path, "w") as f:
        for p in dataset.get("pairs", []):
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    return len(dataset.get("pairs", []))
