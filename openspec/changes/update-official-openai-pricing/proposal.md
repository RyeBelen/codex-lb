## Why

CodexLB's active catalog does not contain every current GPT-6 family model,
and its public-catalog refresh can replace rates with third-party values. It
also prices the accepted `ultrafast` service tier as Standard even though
OpenAI now publishes a distinct multiplier. New request costs can therefore be
missing or understated.

## What Changes

- Make current OpenAI-published GPT-5.6 and GPT-6 family token rates the
  authoritative catalog entries, ahead of models.dev and LiteLLM supplements.
- Add GPT-6.2 Astra, GPT-6.2 Sol, and GPT-6.1 Terra prices and canonical alias
  resolution.
- Price Ultrafast requests using OpenAI's published model multiplier, including
  the temporary GPT-6.2 promotional multiplier and long-context rates.
- Keep runtime refreshes, generated snapshots, and offline fallback behavior
  for models not maintained from OpenAI's official pricing documentation.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `upstream-metadata`: Official OpenAI prices are authoritative for maintained
  frontier models while third-party catalogs remain supplemental.
- `api-keys`: Cost accounting recognizes current GPT-6 family aliases and
  Ultrafast pricing.

## Impact

- Affected code: pricing models, catalog merge/install paths, and metadata
  snapshot generation.
- Affected tests: pricing calculations, catalog validation, and metadata
  generation.
- Existing non-NULL historical costs remain unchanged; future and repairable
  NULL costs use the corrected active catalog.
