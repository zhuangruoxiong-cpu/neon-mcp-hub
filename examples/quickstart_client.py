#!/usr/bin/env python3
"""Minimal zero-dependency Python client calling Neon B2B MCP Server over stdio."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent.parent / "neon_mcp_server.py"


def main() -> None:
    proc = subprocess.Popen(
        [sys.executable, str(SERVER)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    )
    assert proc.stdin and proc.stdout
    for req in [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize"},
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "sec_edgar_filings",
                "arguments": {"ticker": "NVDA", "max_items": 2},
            },
        },
    ]:
        proc.stdin.write(json.dumps(req) + "\n")
        proc.stdin.flush()
        print(proc.stdout.readline().strip())
    proc.stdin.close()
    proc.wait(timeout=10)


if __name__ == "__main__":
    main()
