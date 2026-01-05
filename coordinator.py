# coordinator.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import httpx
from hashing import HashRing


NODES = ["http://localhost:7001", "http://localhost:7002", "http://localhost:7003"]
RING = HashRing(nodes=NODES, replicas=100)
DEFAULT_N, DEFAULT_R, DEFAULT_W = 3, 2, 2
app = FastAPI()


class PutBody(BaseModel):
    key: str
    value: str
    consistency: str = "eventual" # or "strong"
    N: int = DEFAULT_N
    W: int = DEFAULT_W


class GetBody(BaseModel):
    key: str
    consistency: str = "eventual" # or "strong"
    N: int = DEFAULT_N
    R: int = DEFAULT_R


async def healthy(client: httpx.AsyncClient, url: str) -> bool:
    try:
        r = await client.get(f"{url}/health", timeout=1.0)
        return r.status_code == 200
    except Exception:
        return False


@app.post("/put")
async def put(body: PutBody):
    pref = RING.preference_list(body.key, body.N)
    acks = 0
    async with httpx.AsyncClient() as client:
        for url in pref:
            try:
                r = await client.post(f"{url}/put", json={"key": body.key, "value": body.value})
                if r.status_code == 200 and r.json().get("ok"):
                    acks += 1
                if body.consistency == "eventual" and acks >= 1:
                    return {"ok": True, "acks": acks, "mode": "eventual"}
                if body.consistency == "strong" and acks >= body.W:
                    return {"ok": True, "acks": acks, "mode": "strong"}
            except Exception:
                continue
    if acks == 0:
        raise HTTPException(503, detail="no replicas reachable")
    return {"ok": False, "acks": acks, "need": body.W}


@app.post("/get")
async def get(body: GetBody):
    pref = RING.preference_list(body.key, body.N)
    results = []
    async with httpx.AsyncClient() as client:
        for url in pref:
            try:
                r = await client.get(f"{url}/get/{body.key}")
                if r.status_code == 200:
                    results.append(r.json())
                    if body.consistency == "eventual" and len(results) >= 1:
            # return first non-empty if available
                        v = next((x for x in results if x.get("found")), None)
                        return v or results[0]
                    if body.consistency == "strong" and len(results) >= body.R:
                        break
            except Exception:
                continue
    if not results:
        raise HTTPException(503, detail="no replicas reachable")
    # merge by LWW
    found = [x for x in results if x.get("found")]
    if not found:
        return {"key": body.key, "value": None, "found": False, "ts": None, "origin": None}
    latest = max(found, key=lambda x: x.get("ts") or 0)
    return latest