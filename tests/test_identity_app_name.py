"""The identity is this application's own (HIVEMIND-CRYPTO-1 §2).

Before this change the entry point called ``NodeIdentity()`` and shared
``~/.config/hivemind/_identity.json`` with every other HiveMind application of
the user, so a satellite, a bridge and the CLI on one account presented one
identifier and one static key. The application now names itself, and hands that identity to the client:
without ``identity=`` the client builds ``NodeIdentity()`` itself and presents
the shared Noise and RSA keys under this application's access key.
"""
from unittest.mock import MagicMock, patch

import pytest

APP_NAME = "deltachat-bridge"


def _identity():
    identity = MagicMock()
    identity.password = "correct-horse-battery-staple-92"
    identity.access_key = "sat-key"
    identity.site_id = "site"
    identity.default_master = "ws://hub"
    identity.default_port = 5678
    return identity


class _Stop(Exception):
    """Raised by the patched client's connect(): the run ends right after
    the client is built, which is all these tests look at."""


def test_the_bridge_asks_for_its_own_identity_and_hands_it_to_the_bridge():
    import asyncio
    from unittest.mock import AsyncMock
    from hm_deltachat_bridge import __main__ as entry
    identity = _identity()
    with patch.object(entry, "NodeIdentity", return_value=identity) as ctor, \
         patch.object(entry, "HiveMindDeltaChatBridge") as bridge:
        bridge.return_value.start = AsyncMock(side_effect=_Stop)
        bridge.return_value.stop = AsyncMock()
        with pytest.raises(_Stop):
            asyncio.run(entry._amain("a@b", "pw", "", "", "", 0))
    ctor.assert_called_once_with(app_name=APP_NAME)
    assert bridge.call_args.kwargs.get("identity") is identity, (
        "the bridge was built without the application's identity")


def test_the_missing_identity_hint_names_the_bridge_identity():
    import asyncio
    from hm_deltachat_bridge import __main__ as entry
    identity = _identity()
    identity.access_key = ""
    with patch.object(entry, "NodeIdentity", return_value=identity), \
         pytest.raises(RuntimeError) as error:
        asyncio.run(entry._amain("a@b", "pw", "", "", "", 0))
    assert f"'hivemind-client --app {APP_NAME} set-identity'" in str(error.value)
