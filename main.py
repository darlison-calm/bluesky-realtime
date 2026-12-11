import asyncio
import json
import sys

import websockets

URI = (
    "wss://jetstream.us-east.bsky.network/xrpc/network.bsky.jetstream.subscribeEvents"
    "?collections=app.bsky.feed.post&kinds=commit"
)

def process_message(message):
    """Processa uma mensagem do Jetstream, já convertida de JSON."""
    event = message["payload"]
    operation = event["operation"]  # create, update ou delete
    # Campos que existem em todas as operações
    did = event["did"]  # Id da conta que publicou
    rkey = event["rkey"]  # chave do registro
    post_link = f"https://bsky.app/profile/{did}/post/{rkey}"

    if operation == "delete":
        # Um delete não tem record: só did e rkey identificam o post
        print(f"deleted: {did}+{rkey}")
        return

    # Daqui para baixo, só create e update: os dois têm record
    record = event["record"]
    text = record.get("text")
    langs = record.get("langs")
    print(post_link, langs)

async def read_from_wb(uri):
    async with websockets.connect(uri) as ws:
        async for frame in ws:
            message = json.loads(frame)
            yield message

async def read_from_file(file_path):
    with open(file_path, mode="r", encoding="utf-8") as f:
        for line in f:
            message = json.loads(line)
            yield message

async def run_source(source):
   async for message in source:
       process_message(message)

async def main():
    if (len(sys.argv) > 1):
        file_path = sys.argv[1]
        await run_source(read_from_file(file_path))
    else:
        await run_source(read_from_wb(URI))

if __name__ == "__main__":
    asyncio.run(main())
