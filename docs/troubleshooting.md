# Troubleshooting
<!-- agent-hint
covers: the errors that the bridge and the server show, and their repair
source: hm_deltachat_bridge/__main__.py, hm_deltachat_bridge/__init__.py, pyproject.toml
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/troubleshooting.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease) ;; *) exit 1;; esac; done
see: configuration.md
-->

Each section starts with what you see.

## `HiveMind refused this identity: invalid api key`

The access key is wrong, or the server does not know it. Give the bridge the access key that `add-client` printed for it. `hivemind-core list-clients` on the server lists the registered clients.

## `protocol v3 Noise handshake FAILED (wrong password or tampered negotiation)`

The password of the bridge does not agree with the password that the server stores for this access key. Store the correct one with `hivemind-client --app deltachat-bridge set-identity --password "<password>"`, or give it with `--password`.

## `NodeIdentity not set`

```text
RuntimeError: NodeIdentity not set, please pass key/password/host or call 'hivemind-client --app deltachat-bridge set-identity'
```

The bridge has no access key, no password or no host. Store them with `set-identity`, or give `--key`, `--password` and `--host`.

## `Invalid Node ID!` from `allow-msg`

`allow-msg` and `reset-noise-pin` accept a node ID or an access key. They do not accept a client name. `hivemind-core list-clients` shows the node IDs.

## The bridge connects but sends no reply

- The server must allow `recognizer_loop:utterance` for the client: `hivemind-core allow-msg recognizer_loop:utterance "<node id>"`.
- The server must have an agent that answers with `speak`. With no agent, a question gets no answer.
- The log shows `got speak message without deltachat_addr` when a reply does not return the context of the request.

## The bridge does not connect

Check `--host` and `--port`. The bridge does not read the port that `set-identity --port` stores.

When the first connection fails, the process shows the error and does not exit. Stop it, repair the cause and start it again. See [issue 68](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/68).

## `client Noise static key contradicts the pinned key`

The server records the key of a client on its first connection, and refuses another key for the same access key. A client that loses its key file, for example on another machine, has a different key. Remove the recorded key on the server, then start the bridge again. `hivemind-core list-clients` shows the node ID of the client:

```bash
hivemind-core reset-noise-pin "<node id>"
```

## `server Noise static key CHANGED`

The client records the key of the server on the first connection. It refuses a different key. If you did not replace the server, another machine can be at that address. If you installed the server again, remove the recorded key on the bridge machine:

```bash
hivemind-client --app deltachat-bridge forget-server
```

The command takes the host and the port from the identity file. If the bridge uses a different host or port, give them with `--host` and `--port`.

## The install fails

The `deltachat` package publishes wheels only for Linux on x86_64 and aarch64, and for Python up to 3.13. Use one of Python 3.11, 3.12 or 3.13.

---
[← Configuration](configuration.md) · [Home](index.md)
