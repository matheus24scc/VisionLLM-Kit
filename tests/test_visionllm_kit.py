import os, tempfile, json
from visionllm_kit import core

def test_add_validate_export():
    d = tempfile.mkdtemp(); ds_path = os.path.join(d, "ds.json")
    ds = {}
    core.add_pair(ds, "a.png", "descreva")
    assert len(ds["pairs"]) == 1
    bad = core.validate(ds, d)
    assert any("ausente" in b[0] for b in bad)
    p = os.path.join(d, "a.png"); open(p, "w").write("x")
    assert core.validate(ds, d) == []
    out = os.path.join(d, "o.jsonl")
    assert core.export_jsonl(ds, out) == 1
