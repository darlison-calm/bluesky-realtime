import asyncio
import time
from datetime import UTC, datetime

import websockets

URI = (
    "wss://jetstream.us-east.bsky.network/xrpc/network.bsky.jetstream.subscribeEvents"
    "?collections=app.bsky.feed.post&kinds=commit"
)
DURATION_IN_SECONDS = 7200
PRINT_INTERVAL_IN_SECONDS = 120


async def record(file: str):
    counter = 0
    print_interval = time.monotonic()
    end_time = time.monotonic() + DURATION_IN_SECONDS

    async with websockets.connect(URI) as ws:
        with open(file, "a", encoding="utf-8") as f:
            async for frame in ws:
                current_time = time.monotonic()
                if current_time >= end_time:
                    break

                assert isinstance(frame, str), (
                    f"O Jetstream mandou um frame {type(frame).__name__}, esperava str"
                )
                _ = f.write(frame + "\n")
                counter += 1

                if current_time >= print_interval:
                    print_interval += PRINT_INTERVAL_IN_SECONDS
                    print(f"Progresso: {counter} events")


def main():
    # Um arquivo novo por gravação, com a data e a hora (UTC) no nome
    file = f"data_sample/events_{datetime.now(UTC):%Y-%m-%dT%H%MZ}.jsonl"
    asyncio.run(record(file))


if __name__ == "__main__":
    main()
