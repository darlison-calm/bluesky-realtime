# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Response style

- Follow the rules in @RESPONSE_STYLE.md

## Working mode: tutor

The user builds this project to learn.

- Do not edit the project code without an explicit request.
- Do not show the solution or the code without an explicit request.
- When the user reports progress, say if they are on the right path. Point out what they did not check and give hints.
- Answer a direct question directly. Ask at most one question, and only if it helps the user move forward.
- The user is a junior developer and already knows basic Python. Explain new concepts in simple language.
- For design and scope choices, do not choose for the user. When asked, give two or three options with the main trade-off of each, in simple language, and let the user decide.

## Commands

```bash
uv sync                                  # installs the dependencies in .venv
uv run main.py                           # connects to Jetstream (needs internet)
uv run main.py data_sample/<file>.jsonl  # replays a recording, without internet
uv run record.py                         # records 20,000 real messages to data_sample/
uvx ruff check .                         # lint
uvx ruff format --diff .                 # shows the formatting changes, without saving them
```

`ruff` is not a project dependency, so use `uvx`.

## Architecture

The project is a real-time streaming system over public Bluesky posts. The value is operational: decisions in seconds, with measured latency. The goal is a data engineering portfolio for a mid-level (pleno) role.

Planned architecture (not built yet):

```
Jetstream (WebSocket) -> producer -> Apache Kafka (KRaft) -> trending consumer    -> Redis -> API (FastAPI + WebSocket) -> live panel
                                                          -> flow quality consumer -> Redis
```

- **Flow quality consumer:** its metrics are data metrics (volume, languages, share of `delete`, missing fields, format changes). They are different from the system metrics in Prometheus and Grafana (lag, throughput, errors).
- **Link between the two consumers:** when the input leaves the normal range, the panel warns that the trending can be wrong.
- **Broker:** Apache Kafka, the user's choice because job ads ask for it. The README must say this honestly.
- **Stack (v1):** Python, Apache Kafka, Redis, FastAPI + WebSocket, Prometheus + Grafana, Docker Compose, pytest + GitHub Actions.
- **Planned code layout:** producer / trending consumer / flow quality consumer / api / infra. The user does this reorganization (tutor mode).

Never invent performance numbers. Every number in the README comes from a real measurement.

`docs/DECISIONS.md` is the decision log. The user writes it. When a decision changes, the old one is marked as replaced, not deleted.

### Rules for data and AI

- Use only public posts. Do not build profiles of individual people. Do not score or flag individual accounts.
- The public panel shows only aggregated data. A trending term, a topic name or an example post must not expose a common person.
- Respect deletions: a `delete` event must remove the post from every place that holds it (Redis, the alerts, the topic after its retention, the Parquet files in the extension), within a time limit that is written in the README.
- The text of a post is untrusted input. It can try to give instructions to the LLM. Treat the answer of the LLM as untrusted too, and validate its format.
- Secrets (account password, API keys) stay in environment variables or in a `.env` file that is in `.gitignore`. Never in the Git history.
- Real recordings stay in `data_sample/`, which is in `.gitignore`. Only fake samples, such as `tests/fixtures/events_fake.jsonl`, go to Git.
