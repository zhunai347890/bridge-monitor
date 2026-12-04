# bridge-monitor

**Cross-chain bridge status and route monitoring utilities.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## Overview
Collect and compare public bridge route data: endpoint reachability, chain-id consistency and latency. This is a monitoring tool, not a bridge client and not a custodian.

## Features
- Endpoint registry for multiple chains and bridge providers.
- JSON-RPC `eth_chainId` health probe (read-only).
- Latency sampling with simple statistics.
- JSON snapshot output for history diffing.

## Quick start
```bash
git clone https://github.com/zhunai347890/bridge-monitor.git
cd bridge-monitor
cp .env.example .env
python src/bridge_monitor.py --config examples/endpoints.json
```

## Configuration
`examples/endpoints.json` is a list of `{name, url, expected_chain_id}` objects. Use public or your own RPC endpoints; never put authenticated secrets in this file.

## Safety
Monitoring is read-only. Do not build transaction relaying or custody features on top of this skeleton without a separate security review.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
