"""Bridge endpoint monitoring skeleton (read-only)."""
from __future__ import annotations

import argparse
import json
import statistics
import time
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Endpoint:
    name: str
    url: str
    expected_chain_id: int


@dataclass
class ProbeResult:
    name: str
    ok: bool
    latency_ms: float | None
    chain_id: str | None
    detail: str


def probe(ep: Endpoint, timeout: float = 4.0) -> ProbeResult:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_chainId", "params": []}).encode()
    req = urllib.request.Request(ep.url, data=payload, headers={"Content-Type": "application/json"})
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        latency = (time.time() - started) * 1000
        chain_id = str(body.get("result", ""))
        return ProbeResult(ep.name, True, round(latency, 1), chain_id, "ok")
    except Exception as exc:  # network errors are expected during monitoring
        return ProbeResult(ep.name, False, None, None, type(exc).__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Bridge endpoint monitor")
    parser.add_argument("--config", default="examples/endpoints.json")
    args = parser.parse_args()
    path = Path(args.config)
    if not path.exists():
        print("No config found. See examples/endpoints.json")
        return
    eps = [Endpoint(**x) for x in json.loads(path.read_text(encoding="utf-8"))]
    results = [probe(ep) for ep in eps]
    ok_latency = [r.latency_ms for r in results if r.latency_ms is not None]
    print(json.dumps({
        "results": [asdict(r) for r in results],
        "healthy": sum(1 for r in results if r.ok),
        "avg_latency_ms": round(statistics.mean(ok_latency), 1) if ok_latency else None,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
