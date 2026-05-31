# Architecture

Binance Square Agent is organized around typed data flow rather than free-form prompting.

## Pipeline

```text
Scheduler
  -> Orchestrator
  -> Data tool layer
  -> Typed context packs
  -> Type-specific writer
  -> Validator
  -> Human review queue
  -> Notification
  -> Manual publish or optional publishing adapter
```

## Tool Layer

The tool layer fetches and normalizes data into provenance-wrapped fields:

- Market ranking and price movement.
- BTC/ETH macro and technical context.
- Altcoin project identity and sector.
- Tokenomics and unlocks.
- Futures funding and open interest.
- DEX liquidity and volume.
- Holder concentration and smart-money signals.

Every field includes:

- `source_name`
- `source_url`
- `source_type`
- `confidence`
- `raw_value`
- `normalized_value`
- `fetched_at`

## Context Packs

Context packs are typed by content family:

- `altcoin_trade_post`
- `mainstream_trade_post`
- `knowledge_article`

This prevents BTC/ETH posts from using altcoin-only metrics and prevents altcoin posts from inventing missing on-chain data.

## Writer

The writer should not be a generic article generator. It should behave like a domain-specific adapter:

- Use only available source-backed fields.
- Skip missing fields silently.
- Give a directional market view for trade posts.
- Keep risk disclosure short.
- Avoid unsupported claims.

## Validator

The validator runs before any human review or publishing step. It checks:

- Unsupported metrics.
- Missing-data filler text.
- Repeated symbols.
- Altcoin style balance.
- Mainstream versus altcoin topic separation.
- Directional bias for trade posts.

## Human Review

The system is designed to keep human approval in the loop. Auto-publishing is intentionally disabled in the public skeleton.
