PROPRIETARY — CYAN ECLIPSE TECHNOLOGIES LLC · COMPANY INTELLECTUAL PROPERTY

<img src="assets/logo.png" alt="The White Report" width="440">

# The White Report — MCP Server

**Remote MCP server for The White Report** (thewhitereport.com — "Where Super Intelligence Meets Money").

The White Report is the financial conflict-of-interest engine for the news. Its lead capability is **Follow That Money**: who owns the outlets covering a story and who holds what in the companies in the headlines, every stake cited to its public filing. The server also serves the White Report news archive: stories, search, full text, market snapshot, and graded calls.

- **Endpoint:** `https://thewhitereport.com/mcp.php`
- **Transport:** Streamable HTTP (stateless JSON-RPC over POST)
- **Auth:** None — public, read-only, free
- **Server name / version:** `white-report` v0.3.0
- **Info for agents & builders:** https://thewhitereport.com/agents

This repository contains the public listing metadata (`server.json`, `glama.json`) and documentation for the hosted server. The server itself runs at the endpoint above; no local install is required or offered.

## Tools

### Follow That Money

| Tool | Description |
| --- | --- |
| `latest_impact` | The current story clusters — each with topic, headline, capture time, covering outlets, and a money split (counts by stake direction and evidence tier). Optional `limit` (1–20, default 10), newest capture first. |
| `story_money_trail` | For one cluster, per-outlet stake rows exactly as the dataset records them — stake type, direction with label (LONG / SHORT / BOTH / CHANGED / NOT DISCLOSED), position label, evidence tier, as-of filing date, citation. Requires `cluster_id`; optional `outlet` substring filter. |
| `headline_weight` | For one cluster, per-source headline weighting — stake direction plus evidence_strength and filing_freshness components exposed individually; the weight formula is shipped in the response. Requires `cluster_id`; optional `outlet` substring filter. |

A NOT DISCLOSED direction means no public filing data shows a stake — an absence of disclosure, never proof of no stake. A not-disclosed direction returns weight `null` labelled NOT DISCLOSED — never zero, never neutral.

### News archive

| Tool | Description |
| --- | --- |
| `get_latest` | Newest White Report articles (headline, summary, dates, URLs). Optional `limit` (1–20, default 5). |
| `search_articles` | Search the article archive by keyword (headline, summary, key facts, entities, tickers). Requires `query`; optional `limit` (1–20, default 10). |
| `get_article` | Full machine-readable article (the JSON twin: facts, sources, call, full text). Requires `slug`. |
| `market_snapshot` | Market snapshot: crypto top 5, SI stocks, and metrics, with the snapshot timestamp. |
| `get_ticker` | DEPRECATED alias of `market_snapshot` — same handler, same result; use `market_snapshot`. |
| `get_scoreboard` | Every dated public call The White Report has made, its grade date, and its grade (`null` while pending). |

### Machine-format feeds

| Tool | Description |
| --- | --- |
| `calls_list` | Machine format (`wr.calls.v1`, testnet): sealed per-call envelopes from the graded-calls ledger, with optional `asset` / `state` filters. |
| `calls_get` | Machine format (`wr.calls.v1`, testnet): the full sealed envelope for one `call_id` (e.g. `ep.6`). |
| `calls_since` | Machine format (`wr.calls.v1`, testnet): call envelopes with `published_at` after an ISO-8601 UTC timestamp. |
| `event_briefs_list` | Machine format (`wr.event.v1`, testnet): the scheduled-event coverage calendar and brief index (id, version, event, sla_met). |
| `event_brief_get` | Machine format (`wr.event.v1`, testnet): one sealed event brief envelope by `id` (optional `version`, default latest). |
| `telemetry_latest` | Machine format (`wr.telemetry.v1`, testnet): the latest sealed compile envelope per telemetry metric (optional `metric` filter). |
| `telemetry_series` | Machine format (`wr.telemetry.v1`, testnet): every sealed compile envelope for one `metric`, oldest first. |

Naming note: the tool names mix conventions by family — article tools are verb-first (`get_*`, `search_articles`), the Follow That Money tools are capability-named, and the machine-format families are family-first (`calls_*`, `event_briefs_*`/`event_brief_get`, `telemetry_*`, mirroring their `wr.*.v1` format ids). The names are a live public contract (referenced by the site's agent setup instructions and external clients), so they are not renamed; each tool's description names its family, its siblings, and its distinct job.

## Connect

### Claude Code

```bash
claude mcp add --transport http white-report https://thewhitereport.com/mcp.php
```

### MCP client config (Claude Desktop via `mcp-remote`, Cursor, VS Code, Windsurf, etc.)

```json
{
  "mcpServers": {
    "white-report": {
      "url": "https://thewhitereport.com/mcp.php"
    }
  }
}
```

For clients that only support stdio servers, bridge with `mcp-remote`:

```json
{
  "mcpServers": {
    "white-report": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://thewhitereport.com/mcp.php"]
    }
  }
}
```

## Citation & reuse

Facts and figures may be quoted with attribution — "The White Report (thewhitereport.com)" — and a link to the source article. Republishing complete articles requires permission; summaries and facts with attribution do not. When an article makes a call, the JSON twin carries it verbatim, and The White Report grades its calls publicly after the fact (see `get_scoreboard`).

## Also available

- Per-article JSON twins: `https://thewhitereport.com/f/{slug}.json`
- Site descriptor: https://thewhitereport.com/agents.json
- Plain-text site map: https://thewhitereport.com/llms.txt
- RSS: https://thewhitereport.com/feed.xml

Published by Cyan Eclipse Technologies LLC.

© Cyan Eclipse Technologies LLC — Proprietary · Company Intellectual Property
