# node.py
from fastapi import FastAPI
from typing import Dict
from models import KVItem, WriteRequest, ReadResponse


app = FastAPI()


STORE: Dict[str, KVItem] = {}
NODE_ID = "localhost:7001" # overwritten at startup via env or CLI


@app.get("/health")
def health():
    return {"ok": True, "node": NODE_ID}


@app.get("/get/{key}", response_model=ReadResponse)
def get_key(key: str):
    item = STORE.get(key)
    if not item:
        return ReadResponse(key=key, value=None, ts=None, origin=None, found=False)
    return ReadResponse(key=key, value=item.value, ts=item.ts, origin=item.origin, found=True)


@app.post("/put")
def put_item(req: WriteRequest):
    from time import time as now
    ts = req.ts or now()
    cur = STORE.get(req.key)
    if (not cur) or (ts >= cur.ts): # LWW
        STORE[req.key] = KVItem(key=req.key, value=req.value, ts=ts, origin=NODE_ID)
        return {"ok": True, "ts": ts, "node": NODE_ID}
    return {"ok": False, "reason": "stale_write", "ts": cur.ts}


@app.delete("/del/{key}")
def del_key(key: str):
    existed = key in STORE
    STORE.pop(key, None)
    return {"ok": True, "existed": existed, "node": NODE_ID}