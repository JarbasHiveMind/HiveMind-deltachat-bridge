# Configuration
<!-- agent-hint
covers: each option of the command, the identity file, the message flow and the Python class
source: hm_deltachat_bridge/__main__.py, hm_deltachat_bridge/__init__.py, hm_deltachat_bridge/deltabot.py
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/configuration.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease|--python) ;; *) exit 1;; esac; done
see: troubleshooting.md
-->

This page lists the options of `hm-deltachat-bridge` and tells you how a message moves through the bridge.

## Example

```bash
hm-deltachat-bridge \
  --email bot@example.com --email-password "<mailbox password>" \
  --key "<access key>" --password "<password>" \
  --host 192.168.1.100 --port 5678
```

## Options

| Option | Default | Effect |
| :--- | :--- | :--- |
| `--email` | none | Address of the bot |
| `--email-password` | none | Password of the mailbox |
| `--key` | identity file | HiveMind access key |
| `--password` | identity file | HiveMind password |
| `--host` | identity file | Server host. The bridge adds `ws://` when the value has no scheme |
| `--port` | `5678` | Server port. The bridge does not read the stored port |

The command logs at `DEBUG` level. The log shows the text of the messages.

## Identity file

The bridge reads `~/.config/hivemind/deltachat-bridge/_identity.json`. If that file does not exist and the shared `~/.config/hivemind/_identity.json` exists, the bridge reads the shared file and logs a warning. Use one identity for each running bridge.

## Message flow

```mermaid
sequenceDiagram
    participant U as Delta Chat user
    participant B as Bridge
    participant S as hivemind-core
    U->>B: text message
    B->>S: recognizer_loop:utterance (context deltachat_addr)
    S->>B: speak (context deltachat_addr)
    B->>U: reply in the same chat
```

The bridge ignores system messages of Delta Chat. It sends the sender address in `context["deltachat_addr"]`. It sends each `speak` utterance to that address without changes. It drops a `speak` message that has no `deltachat_addr`.

## Connection loss

When the server connection closes, the bridge connects again. The delay starts at 1 second and increases to 60 seconds. When the server refuses the identity after a lost connection, the bridge stops and exits with code 1. A refusal at the first connection does not stop the process ([issue 68](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/68)).

## Python use

`HiveMindDeltaChatBridge` is an asyncio object. Set `allowed_emails` to limit the senders. An empty list allows each sender.

```python
import asyncio
from hm_deltachat_bridge import HiveMindDeltaChatBridge

async def main():
    bridge = HiveMindDeltaChatBridge(
        email="bot@example.com",
        email_password="<mailbox password>",
        key="<access key>",
        password="<password>",
        host="ws://192.168.1.100",
        port=5678,
    )
    bridge.bot.allowed_emails = ["alice@example.com"]
    await bridge.start()
    try:
        await asyncio.Event().wait()
    finally:
        await bridge.stop()

asyncio.run(main())
```

The constructor configures the mailbox, so it needs a real account. It also accepts a ready `client` and `bot` object.

## Test against a real mailbox

`tests/e2e/test_deltachat_live.py` sends real mail. It skips when the first two variables are not set. It needs a checkout and the `test` extra.

| Variable | Meaning |
| :--- | :--- |
| `DELTACHAT_ADDR`, `DELTACHAT_PASSWORD` | Account of the bot |
| `DELTACHAT_PEER_ADDR`, `DELTACHAT_PEER_PASSWORD` | Optional second account that receives the message |

```bash
git clone https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge
cd HiveMind-deltachat-bridge
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/python -m pytest tests/e2e/test_deltachat_live.py
```

---
[← Server setup](setup.md) · [Home](index.md) · [Troubleshooting →](troubleshooting.md)
