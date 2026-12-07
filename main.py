import asyncio
import json
from time import sleep

import websockets


def main():

    URI = (
      "wss://jetstream.us-east.bsky.network/xrpc/network.bsky.jetstream.subscribeEvents"
      "?collections=app.bsky.feed.post&kinds=commit"
    )

    async def listen():
        counter = 1
        async with websockets.connect(URI) as ws:
            async for frame in ws:
                event = json.loads(frame)["payload"]
                if event["operation"] != "delete" :
                    event_seq = event["seq"]   ## número sequencial do stream
                    event_did_account  = event["did"] ## Id da conta que publicou
                    event_rkey = event["rkey"] ##  chave do registro
                    event_text = event["record"]["text"]
                    event_date2 = event["record"]["createdAt"]
                    event_date3 = event["witnessedAt"]
                    post_link = f"https://bsky.app/profile/{event_did_account}/post/{event_rkey}"
                    print(post_link)
                    event_lang = event["record"].get("langs")
                    print(event_lang)
                    counter = counter - 1
                    if (counter == 0):
                        break
    asyncio.run(listen())

if __name__ == "__main__":
    main()
