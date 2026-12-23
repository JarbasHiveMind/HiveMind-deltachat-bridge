# AGENTS.md

`HiveMind-deltachat-bridge` is a HiveMind satellite whose input and output are Delta Chat messages. It sends each message to `hivemind-core` as `recognizer_loop:utterance` and returns each `speak` to the chat of the last message from that sender.

## Map

| Path | Content |
| :--- | :--- |
| `hm_deltachat_bridge/__init__.py` | `HiveMindDeltaChatBridge`: lifecycle, reconnect, message flow |
| `hm_deltachat_bridge/__main__.py` | `hm-deltachat-bridge` command and its options |
| `hm_deltachat_bridge/deltabot.py` | `DeltaChatBot`: thread around the classic `deltachat` library |
| `tests/` | Unit tests with a fake bus and a fake bot |
| `tests/e2e/` | Real `hivemind-core` in the test process (`hivescope`) and a live mailbox test (see below) |
| `Dockerfile`, `wait-for-creds.sh` | Container image. It reads credentials from `/creds/deltachat.env` |
| `docs/index.md` | Reading order of the user docs |

## Setup and test

Python 3.11 to 3.13 on Linux, x86_64 or aarch64 (the `deltachat` wheels).

```bash
uv venv --python 3.13 && uv pip install --python .venv/bin/python --prerelease=allow -e ".[test,e2e]"
.venv/bin/python -m pytest tests/ -q
```

`tests/e2e/test_deltachat_live.py` skips without `DELTACHAT_ADDR` and `DELTACHAT_PASSWORD`. With them, it stops with `KeyError`: it sets `sentbox_watch`, which `deltachat` 2.23.0 does not accept.

## Rules

- The client is `AsyncHiveMessageBusClient`. The bridge connects it in `start()`, not in `__init__`. The constructor also accepts a `client` and a `bot` for tests.

- Each `connect()` call passes `handshake_max_retries`. Without a limit, a bad server blocks the call with no end.

- The client has no reconnect loop. The bridge runs `_reconnect()` on the `close` event and stops on `auth_rejected`.

- The `deltachat` callback runs on a library thread. Move work to the asyncio loop with `asyncio.run_coroutine_threadsafe`.

- The identity uses the application name `deltachat-bridge`.

- The server controls which message types the client can send. The bridge sends only `recognizer_loop:utterance`.

- Send each `speak` utterance to the chat without changes.

## Pull requests

- Open a draft pull request against `dev`. Do not push to `dev` or `master`.

- Use conventional commits. Use `feat:` only for a change that a user can see.

- Keep floor pins only, with no lockfile. All metadata is in `pyproject.toml`.

- Put an AI disclosure at the top of each pull request and issue that an agent writes.

- Do not edit `CHANGELOG.md` or `version.py`.
