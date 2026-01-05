# client.py
import argparse
import asyncio
import httpx


COORD = "http://localhost:8000"


async def put(key, value, consistency):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{COORD}/put", json={"key": key, "value": value, "consistency": consistency})
        print(r.json())


async def get(key, consistency):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{COORD}/get", json={"key": key, "consistency": consistency})
        print(r.json())


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)


    p_put = sub.add_parser("put")
    p_put.add_argument("key")
    p_put.add_argument("value")
    p_put.add_argument("--consistency", default="eventual", choices=["eventual", "strong"])


    p_get = sub.add_parser("get")
    p_get.add_argument("key")
    p_get.add_argument("--consistency", default="eventual", choices=["eventual", "strong"])


    args = p.parse_args()
    if args.cmd == "put":
        asyncio.run(put(args.key, args.value, args.consistency))
    else:
        asyncio.run(get(args.key, args.consistency))