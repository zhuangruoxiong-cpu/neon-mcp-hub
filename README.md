# ⚡ Neon B2B Live Open-Data MCP Suite (`v3.2.1`)

[![CI Tests](https://github.com/zhuangruoxiong-cpu/neon-mcp-hub/actions/workflows/ci.yml/badge.svg)](https://github.com/zhuangruoxiong-cpu/neon-mcp-hub/actions/workflows/ci.yml)
[![Live Portal](https://img.shields.io/badge/Live_Portal-Neon_MCP_Hub-0284c7?style=flat-square)](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-10b981?style=flat-square)](https://modelcontextprotocol.io/)
[![Zero Dependencies](https://img.shields.io/badge/Python_3.10+-Zero_Pip_Deps-6366f1?style=flat-square)](./neon_mcp_server.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

**Zero-dependency Python stdio MCP Server + Cloud-Hosted B2B & Regulatory Open-Data MCP Suite** covering **SEC EDGAR** (10,000+ US tickers), **US OpenFDA Enforcement**, **USITC Harmonized Tariff Schedule (HTS)**, **World Bank Global Procurement**, **NIH ClinicalTrials.gov v2**, **Google DNS-over-HTTPS SPF/DMARC**, **CoinGecko**, **GitHub Releases**, **Remotive Tech Jobs**, and **Apple App Store Reviews**.

🌐 **Interactive Sandbox & Free Invoice-to-CSV Tool**: [https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/)

---

## 💻 Quickstart Option A: Zero-Dependency Local Stdio MCP Server (Free, No API Key Required)

`neon_mcp_server.py` runs on **pure Python 3.10+ standard library** (`0` third-party dependencies).

```bash
# Run immediately via uvx (no git clone needed):
uvx --from git+https://github.com/zhuangruoxiong-cpu/neon-mcp-hub neon-b2b-mcp
```

Or add to **Claude Desktop / Cursor** (`examples/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "neon-b2b-local": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/zhuangruoxiong-cpu/neon-mcp-hub",
        "neon-b2b-mcp"
      ]
    }
  }
}
```

## 🚀 Quickstart Option B: Zero-Install Hosted Cloud MCP (Streamable HTTP)

Connect directly to our **6 live public Official-API MCP endpoints** hosted on Apify Cloud (`veteran_steam_iyn`):

```json
{
  "mcpServers": {
    "neon-b2b-cloud": {
      "url": "https://mcp.apify.com/?actors=veteran_steam_iyn/niche-sec-edgar-10k-kpi-mcp,veteran_steam_iyn/niche-fda-drug-recall-mcp,veteran_steam_iyn/niche-customs-hscode-tariff-mcp,veteran_steam_iyn/niche-public-tender-patent-mcp,veteran_steam_iyn/niche-clinical-trial-grant-mcp,veteran_steam_iyn/niche-domain-whois-dns-mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## 🔥 10 Live Official-API Tools Included

| # | Local Stdio Tool (`neon_mcp_server.py`) | Official Authoritative Data Source | Cloud Endpoint (`Apify Store`) | Docs |
|---|---|---|---|---|
| 1 | `sec_edgar_filings` | **SEC EDGAR** Official API (`10,000+` US tickers) | [Live on Store](https://apify.com/veteran_steam_iyn/niche-sec-edgar-10k-kpi-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-sec-edgar-10k-kpi-mcp.html) |
| 2 | `openfda_recalls` | **US OpenFDA** Drug, Food & Device Enforcement | [Live on Store](https://apify.com/veteran_steam_iyn/niche-fda-drug-recall-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-fda-drug-recall-mcp.html) |
| 3 | `usitc_hts_tariffs` | **USITC** Official Harmonized Tariff Schedule (`HTS`) | [Live on Store](https://apify.com/veteran_steam_iyn/niche-customs-hscode-tariff-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-customs-hscode-tariff-mcp.html) |
| 4 | `worldbank_procurement_tenders` | **World Bank** Global Public Procurement Notices | [Live on Store](https://apify.com/veteran_steam_iyn/niche-public-tender-patent-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-public-tender-patent-mcp.html) |
| 5 | `clinical_trials_search` | **NIH ClinicalTrials.gov** Official REST API v2 | [Live on Store](https://apify.com/veteran_steam_iyn/niche-clinical-trial-grant-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-clinical-trial-grant-mcp.html) |
| 6 | `domain_dns_deliverability` | **Google DNS-over-HTTPS** Live SPF/DMARC Audit | [Live on Store](https://apify.com/veteran_steam_iyn/niche-domain-whois-dns-mcp) | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-domain-whois-dns-mcp.html) |
| 7 | `coingecko_token_overhang` | **CoinGecko** Circulating Supply & FDV Overhang | `niche-crypto-token-unlock-mcp` | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-crypto-token-unlock-mcp.html) |
| 8 | `github_release_diff` | **GitHub** Official Software Releases Diff API | `niche-saas-changelog-diff-mcp` | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-saas-changelog-diff-mcp.html) |
| 9 | `remotive_tech_jobs` | **Remotive** Live Remote Tech Jobs & Salary API | `niche-job-salary-comp-mcp` | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-job-salary-comp-mcp.html) |
| 10 | `appstore_churn_reviews` | **Apple App Store** Customer Reviews RSS JSON API | `niche-appstore-churn-signal-mcp` | [Spec](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/actors/niche-appstore-churn-signal-mcp.html) |

## 🧪 Verify Locally

```bash
python3 -m unittest discover -s tests -v
python3 examples/quickstart_client.py
```

Full machine-readable B2A catalog: [llms.txt](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/llms.txt) · [llms-full.txt](https://zhuangruoxiong-cpu.github.io/neon-mcp-hub/llms-full.txt) · [MIT License](./LICENSE)
