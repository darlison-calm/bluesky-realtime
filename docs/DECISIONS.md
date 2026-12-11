# Decision log

Each decision has:
- **Date:** when the decision was made.
- **Context:** the problem or the question.
- **Choice:** what was decided.
- **Reason:** why this choice.
- **Discarded alternatives:** what was considered and why it was left out.

A new decision goes to the end of the file. If a decision changes, do not delete the old one: mark the old one as "replaced" and point to the new one.

## Index

| No. | Decision | Date |
|---|---|---|
| 1 | The AT URI identifies each post | 2026-12-07 |
| 2 | Recordings in JSON Lines | 2026-12-07 |
| 3 | Record the whole message, without filtering fields | 2026-12-07 |
| 4 | 20,000 messages per recording | 2026-12-07 |
| 5 | A new file per recording, with the date and time in the name | 2026-12-07 |
| 6 | Real recordings out of Git; fake sample in Git | 2026-12-07 |
| 7 | Keep the recording with a burst and record another one | 2026-12-07 |
| 8 | Recording lives in a separate script | 2026-12-07 |
| 9 | Separate the source from the processing, with a single loop | 2026-12-07 |

---

## 1. The AT URI identifies each post

- **Date:** 2026-12-07
- **Context:** the project must identify a post without confusing it with another one, return the post in a feed and find the post when the `delete` arrives.
- **Choice:** use the AT URI, `at://{did}/app.bsky.feed.post/{rkey}`, as the post identifier.
- **Reason:**
  1. A feed points to the posts with the AT URI.
  2. A `delete` carries only `did` and `rkey`, and these two fields are enough to build the AT URI.
- **Discarded alternatives:**
  - The `bsky.app` link: it works for people, but the feed does not use this link.
  - The `cid`: it changes when the post is edited and it does not come in the `delete`.
- **Details:** `docs/FIELDS_USAGE.md`.

## 2. Recordings in JSON Lines

- **Date:** 2026-12-07
- **Context:** the recorded messages must be read as if they came from the connection.
- **Choice:** JSON Lines (`.jsonl`): one JSON message per line.
- **Reason:**
  1. The program reads one line at a time, the same way it receives one message at a time from the connection.
  2. The recording adds one line for each message that arrives.
  3. If the recording stops in the middle, only the last line can be incomplete.
- **Discarded alternatives:**
  - One big JSON list: the program must load the whole file into memory, and an interrupted recording makes the whole file invalid (the final `]` is missing).

## 3. Record the whole message, without filtering fields

- **Date:** 2026-12-07
- **Context:** the recording can keep only the fields used today or the whole message.
- **Choice:** record the whole message, as it arrives.
- **Reason:** future tests can need a field that the program does not use yet (for example, `labels` or `reply`).
- **Discarded alternatives:**
  - Record only the fields used today: smaller files, but a new need forces a new recording.

## 4. 20,000 messages per recording

- **Date:** 2026-12-07
- **Context:** the recording needs examples of the rare cases: `delete`, `update` and posts without `langs`.
- **Choice:** 20,000 messages per recording.
- **Reason:** with the proportions of the first sample (`update` at 0.1% and `delete` at 4.4%), 20,000 messages give several examples of each rare case.
- **Consequence:** each recording takes 28 MB to 43 MB, and the recording lasts a few minutes.
- **Discarded alternatives:** none recorded.

## 5. A new file per recording, with the date and time in the name

- **Date:** 2026-12-07
- **Context:** the program writes with the `"a"` mode (append to the end). With a fixed name, a new recording mixes with the previous one.
- **Choice:** the file name has the date and time of the recording in UTC, for example `events_2026-12-07T2100Z.jsonl`.
- **Reason:** each recording stays separate, and the name tells when the recording happened.
- **Known limit:** two recordings in the same minute go to the same file.
- **Discarded alternatives:**
  - A file with a fixed name: the recordings mix.

## 6. Real recordings out of Git; fake sample in Git

- **Date:** 2026-12-07
- **Context:** the tests need recorded messages, but the real recordings have the text and the `did` of real people.
- **Choice:**
  - The real recordings stay in `data_sample/`, which is in `.gitignore`.
  - A small sample, written by hand with fake data, stays in `tests/fixtures/events_fake.jsonl` and goes to Git.
- **Reason:**
  1. The project respects deletions. A post deleted by its author stays in the Git history.
  2. A public repository exposes the texts to anyone.
  3. Each recording has tens of MB and makes the repository heavy.
- **Discarded alternatives:**
  - Send the real recordings to Git: it breaks the deletion rule.

## 7. Keep the recording with a burst and record another one

- **Date:** 2026-12-07
- **Context:** in the first recording, a single bridge account (Bridgy) published 85% of the 20,000 messages in 70 seconds.
- **Choice:** keep this recording, with `_rajada` in the name, and record a second sample.
- **Reason:** the project has two examples: a moment with a burst and a more normal moment. The second recording also had a smaller burst (39% from one account), which shows that bursts are common.
- **Consequence:** the two recordings take about 70 MB.
- **Discarded alternatives:**
  - Delete the first one and record again: it loses a real example of a burst, and the new recording can have another burst.

## 8. Recording lives in a separate script

- **Date:** 2026-12-07
- **Context:** `main.py` recorded the messages, but it also needs to listen and process.
- **Choice:** the recording lives in `record.py`. `main.py` listens and processes.
- **Reason:** each file has only one job.
- **Discarded alternatives:**
  - Record and process in the same program: it mixes two jobs.

## 9. Separate the source from the processing, with a single loop

- **Date:** 2026-12-07
- **Context:** the program must read messages from the live connection or from a `.jsonl` file.
- **Choice:**
  1. One function for each source (`read_from_wb` and `read_from_file`). Both are `async` generators and deliver one message at a time.
  2. One processing function (`process_message`), outside the sources.
  3. A single loop (`run_source`) connects the source to the processing.
  4. The command line selects the source with `sys.argv`: with a file path, the program reads the file; without an argument, it connects live.
- **Reason:**
  1. The processing code stays in one place.
  2. The code tested with the file is the same code that runs live.
- **Discarded alternatives:**
  - The processing inside each source: repeated code.
  - Two loops, one for each source: repeated code. This version had a bug, because one of the loops passed the file path to the processing instead of the message.
  - `argparse`: more complete, but `sys.argv` is enough for a single argument.
