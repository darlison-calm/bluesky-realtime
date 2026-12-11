import asyncio
import json
from datetime import UTC, datetime

import websockets

URI = (
    "wss://jetstream.us-east.bsky.network/xrpc/network.bsky.jetstream.subscribeEvents"
    "?collections=app.bsky.feed.post&kinds=commit"
)
TOTAL = 20000


def main():
    # Um arquivo novo por gravação, com a data e a hora (UTC) no nome
    file = f"data_sample/events_{datetime.now(UTC):%Y-%m-%dT%H%MZ}.jsonl"

    async def record():
        counter = TOTAL
        async with websockets.connect(URI) as ws:
            with open(file, "a", encoding="utf-8") as f:
                async for frame in ws:
                    message = json.loads(frame)
                    f.write(json.dumps(message, ensure_ascii=False) + "\n")
                    counter = counter - 1
                    print(counter)
                    if counter == 0:
                        break

    asyncio.run(record())


if __name__ == "__main__":
    main()
