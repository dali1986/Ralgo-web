"""Verify Ralgo ZIPs without executing or extracting the art. Python 3.10+."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
import zipfile

root = Path(__file__).resolve().parent
sha = lambda x: hashlib.sha256(x).hexdigest()
def require(ok, label):
    if not ok:
        raise ValueError(label)

def check(name, digest):
    z = root / name
    require(sha(z.read_bytes()) == digest, "ZIP digest differs")
    work = z.stem
    prefix = work + "/genesis/"
    with zipfile.ZipFile(z) as a:
        names = a.namelist()
        require(len(names) == len(set(names)), "duplicate entry")
        require(all(k.startswith(work + "/") and ".." not in PurePosixPath(k).parts and "\\" not in k for k in names), "unsafe path")
        require(a.testzip() is None, "CRC failure")
        manifest = a.read(prefix + "manifest-sha256.txt")
        sealed = json.loads(a.read(work + "/" + work + ".record.json"))
        first, = sealed["entries"]
        require(sha(manifest) == sealed["genesis"]["digest"] == first["genesis"], "wrong genesis")
        require(first["type"] == "sealed" and first["hash"] == sealed["head"] and first["prev"] == "0"*64, "seal")
        require(first == json.loads(a.read(work + "/ledger/ledger.jsonl")), "ledger differs")
        raw = {k:v for k,v in first.items() if k!="hash"}
        require(sha(json.dumps(raw,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()) == first["hash"], "seal hash")
        for index in ["tagmanifest-sha256.txt","manifest-sha256.txt"]:
            listed = set()
            for line in a.read(prefix + index).decode().splitlines():
                h,path = line.split("  ",1)
                require(path not in listed and sha(a.read(prefix+path))==h, path)
                listed.add(path)
        require({k.removeprefix(prefix) for k in names if k.startswith(prefix+"data/")}==listed,"payload inventory")
        print("PASS", name, len(listed), "files", sha(manifest))

table = {line.split("  ")[1]:line.split("  ")[0] for line in (root/"SHA256SUMS").read_text().splitlines()}
require(set(table)=={i+".zip" for i in ("fire","light","water","temper","tapestry")},"batch list")
failed = False
for name,h in table.items():
    try:
        check(name,h)
    except Exception as exc:
        print("FAIL",name,str(exc))
        failed=True
sys.exit(int(failed))
