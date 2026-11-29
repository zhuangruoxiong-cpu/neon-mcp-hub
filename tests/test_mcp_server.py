"""Automated unit and live smoke tests for neon_mcp_server.py."""

from __future__ import annotations

import json
import os
import unittest

import neon_mcp_server as srv


class TestNeonMcpServer(unittest.TestCase):
    def test_initialize_and_list_tools(self) -> None:
        init_resp = srv.handle_rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertIsNotNone(init_resp)
        assert init_resp is not None
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "neon-b2b-mcp")

        list_resp = srv.handle_rpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertIsNotNone(list_resp)
        assert list_resp is not None
        tools = list_resp["result"]["tools"]
        self.assertEqual(len(tools), 10)
        names = {t["name"] for t in tools}
        self.assertIn("sec_edgar_filings", names)
        self.assertIn("usitc_hts_tariffs", names)
        self.assertIn("openfda_recalls", names)

    def test_normalize_apify_payload_aliases(self) -> None:
        p1 = srv._normalize_apify_payload("domain_dns_deliverability", {"domain": "stripe.com"})
        self.assertEqual(p1["domains"], "stripe.com")
        p2 = srv._normalize_apify_payload("sec_edgar_filings", {"ticker_or_cik": "NVDA"})
        self.assertEqual(p2["ticker"], "NVDA")
        p3 = srv._normalize_apify_payload("usitc_hts_tariffs", {"product_keyword": "battery"})
        self.assertEqual(p3["keyword"], "battery")

    def test_unknown_tool_returns_error(self) -> None:
        resp = srv.handle_rpc({
            "jsonrpc": "2.0",
            "id": 99,
            "method": "tools/call",
            "params": {"name": "nonexistent_tool", "arguments": {}},
        })
        assert resp is not None
        self.assertTrue(resp["result"]["isError"])

    def test_live_open_data_smoke(self) -> None:
        if os.getenv("SKIP_LIVE_NETWORK_TESTS") == "1":
            self.skipTest("Network tests skipped")
        for tool_name, args in [
            ("domain_dns_deliverability", {"domain": "stripe.com"}),
            ("usitc_hts_tariffs", {"keyword": "lithium", "max_items": 2}),
        ]:
            resp = srv.handle_rpc({
                "jsonrpc": "2.0",
                "id": 10,
                "method": "tools/call",
                "params": {"name": tool_name, "arguments": args},
            })
            assert resp is not None
            self.assertFalse(resp["result"].get("isError", False))
            body = json.loads(resp["result"]["content"][0]["text"])
            self.assertGreaterEqual(body["count"], 1)


if __name__ == "__main__":
    unittest.main()
