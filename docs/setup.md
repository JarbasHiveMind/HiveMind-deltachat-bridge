# Server setup
<!-- agent-hint
covers: the steps from a new server to the first reply in Delta Chat
source: hm_deltachat_bridge/__main__.py, hm_deltachat_bridge/__init__.py
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/setup.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease) ;; *) exit 1;; esac; done
see: configuration.md
-->

This page takes you from a server with no clients to a reply in a Delta Chat chat.

## Example

On the server, add a client for the bridge. The command makes the access key and the password:

```bash
hivemind-core add-client --name deltachat-bridge --allow recognizer_loop:utterance
```

```text
Database backend: SQLiteDB
Credentials added to database!

Node ID: 1
Admin Privileges: False
Friendly Name: deltachat-bridge
Access Key: d9f07db000d165b549f29f55da540b7f
Password: cf1acc288ad8992cb0390dc00b9249f4
Allowed Message Types: recognizer_loop:utterance
```

On the bridge machine, store the credentials and start the bridge with the mailbox login of the bot:

```bash
hivemind-client --app deltachat-bridge set-identity \
  --key "<access key>" --password "<password>" --host ws://192.168.1.100
hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
```

## Steps

1. Install [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) on the server, then start it. Its documentation tells you how to select the agent that answers.

   ```bash
   uv pip install --prerelease=allow hivemind-core
   hivemind-core listen
   ```

2. Add the client with `add-client`, as in the example. A client can send only the message types that the server allows. The bridge sends one type, `recognizer_loop:utterance`.

   For a client that exists, give its node ID or its access key. `add-client` prints the node ID, and `hivemind-core list-clients` shows it. The server does not accept the client name here:

   ```bash
   hivemind-core allow-msg recognizer_loop:utterance "<node id>"
   ```

   If you give your own `--password` to `add-client`, make it long. The server refuses a password that is easy to guess:

   ```text
   Error: Invalid value for --password: password is too guessable (~23 bits of resistance; 40 required). This is similar to a commonly used password. Use a longer passphrase, or NoiseHandShake with a high-entropy secret. Pass min_bits=0 to bypass this check (not recommended).
   Pass --allow-weak-password to override.
   ```

3. Get a mailbox for the bot. See [Bot mailbox](account.md).

4. Install the bridge.

   ```bash
   uv pip install --prerelease=allow HiveMind-deltachat-bridge
   ```

5. Store the server credentials. Use the application name `deltachat-bridge`, which is the name that the bridge reads.

   ```bash
   hivemind-client --app deltachat-bridge set-identity \
     --key "<access key>" --password "<password>" --host ws://192.168.1.100
   ```

   The command prints the public key of the client and the path of the identity file, `~/.config/hivemind/deltachat-bridge/_identity.json`.

6. Start the bridge.

   ```bash
   hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
   ```

   The bridge logs `== connected to DeltaChat` and then `== connected to HiveMind`.

   The bridge connects to port 5678. It does not read a port from the identity file. If your server uses a different port, give it with `--port`.

7. In a Delta Chat app, open the invite link of the bot or scan its QR code, then send a message. A user needs the invite link or the QR code of the bot. The address alone does not give an encrypted chat, and the bridge shows no link ([issue 70](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/70)). See [Invite link](account.md#invite-link).

---
[← Bot mailbox](account.md) · [Home](index.md) · [Configuration →](configuration.md)
