def test_health():
    from svault.service import Vault
    assert Vault().health()["ok"]
    assert Vault().health()["version"]
