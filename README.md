# svault

Service wrapper around the Sledged custody vault. Orchestrates deposit,
withdraw, and health checks for the vault contracts, and reads payout
settings from a config module.

## Install
```
pip install -e .
```
## Usage
```python
from svault.service import Vault
v = Vault()
v.health()
```
## Layout
- src/svault/ — service and config
- tests/ — unit tests
