# Binance Square Agent

An open-source, source-grounded content operations agent for Binance Square-style crypto market posts.

The project turns live market data, provenance-tagged research packs, type-specific writing rules, and validation gates into a repeatable content workflow. It is designed for creators and maintainers who want to publish consistent crypto market commentary without relying on untraceable AI prose.

## Why This Exists

Crypto content systems often fail in two ways:

- They generate polished but unsupported text.
- They automate publishing before quality, data provenance, and safety gates are mature.

This repository demonstrates a safer architecture:

```text
Scheduler
  -> Orchestrator
  -> Data tools
  -> Typed context packs
  -> Writer
  -> Validator
  -> Human review queue
  -> Notification
  -> Manual publish / optional integration
```

The current public version is intentionally read-only by default. It includes sample tools, schemas, validation logic, and dry-run examples. Production publishing integrations are represented as interfaces and examples, not enabled by default.

## Features

- Provenance wrapper for every data field.
- Separate content contracts for altcoins, BTC/ETH mainstream posts, and knowledge posts.
- Data-source guardrails that prevent spot market data from proving tokenomics, holder concentration, or derivatives claims.
- Writer rules that skip unavailable data instead of filling articles with "data missing" explanations.
- Validator checks for unsupported metrics, repeated symbols, and style distribution.
- Dry-run sample generation with no API keys required.
- Roadmap for integrating on-chain data, smart-money signals, token unlocks, and human review.

## Content Model

The intended daily mix is:

- 3 altcoin top gainer posts.
- 3 altcoin top loser posts.
- 2 BTC posts.
- 2 ETH posts.
- 2 knowledge posts.

For development, the preferred loop is smaller:

- 1 altcoin emotional/data-backed sample.
- 1 altcoin rational/data-backed sample.
- 1 BTC or ETH sample.
- 1 knowledge sample.

Only after those pass human review should a full 12-post pressure test run.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m binance_square_agent.sample_run --output examples/generated_sample.json
python -m pytest
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m binance_square_agent.sample_run --output examples/generated_sample.json
python -m pytest
```

## Configuration

Copy `.env.example` to `.env` if you want to connect optional integrations. The repository works in dry-run mode without secrets.

```bash
cp .env.example .env
```

Never commit `.env`, runtime state, logs, or human review exports.

## Data Sources

The public skeleton is designed around free or public APIs where possible:

- Binance public spot/futures endpoints for tickers, funding, and open interest.
- DEX Screener public API for DEX liquidity.
- CoinGecko public data for market and project metadata.
- Optional future connectors for Etherscan, GMGN, OKX OnchainOS, Arkham, or other on-chain sources.

The project treats unavailable commercial data as unavailable. It does not invent holder concentration, unlock data, smart-money behavior, or exchange inflows.

## Safety Defaults

- No auto-publishing.
- No trading.
- No private keys.
- No wallet signing.
- No Notion or Telegram calls unless the user configures them explicitly.
- Every generated post must pass validation and human review before use.

## Repository Status

This repository is a sanitized open-source framework extracted from a private automation project. It keeps the reusable architecture and removes private credentials, production logs, personal paths, account identifiers, and platform-specific state.

## License

MIT
