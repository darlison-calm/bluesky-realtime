import asyncio
import json

import websockets

URI = (
    "wss://jetstream.us-east.bsky.network/xrpc/network.bsky.jetstream.subscribeEvents"
    "?collections=app.bsky.feed.post&kinds=commit"
)


def process_message(message):
    """Processa uma mensagem do Jetstream, já convertida de JSON."""
    event = message["payload"]
    operation = event["operation"]  # create, update ou delete
    did = event["did"]  # Id da conta que publicou
    rkey = event["rkey"]  # chave do registro
    post_link = f"https://bsky.app/profile/{did}/post/{rkey}"

    if operation == "delete":
        # Um delete não tem record: só did e rkey identificam o post
        print(operation, post_link)
        return

    record = event["record"]
    langs = record.get("langs")  # falta em parte dos posts
    print(operation, post_link, langs)


def main():
    async def listen():
        counter = 5
        async with websockets.connect(URI) as ws:
            async for frame in ws:
                process_message(json.loads(frame))
                counter = counter - 1
                if counter == 0:
                    break

    asyncio.run(listen())


if __name__ == "__main__":
    main()
