## ADDED Requirements

### Requirement: GPT-6 usage costs use current official tier prices

When computing new API-key usage, request-log, reservation, aggregate, or
repairable missing cost for maintained GPT-6 family models, the system MUST
use the authoritative official prices specified by the upstream-metadata
capability. Canonical and dated model aliases MUST resolve to the corresponding
GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Sol,
or GPT-6 Luna entry.

The `priority` and `fast` aliases MUST use Fast rates. The `flex` tier MUST use
Flex rates where published. The `ultrafast` tier MUST multiply the applicable
standard or long-context rates by the model's published Ultrafast multiplier.
Long-context prices MUST apply only above the explicit 272,000 input-token
threshold. Existing non-NULL historical request costs MUST remain unchanged.

#### Scenario: GPT-6.2 Sol Ultrafast uses the promotional multiplier

- **GIVEN** GPT-6.2 Sol standard input/output rates are `2 / 10` USD per million tokens
- **AND** its published Ultrafast multiplier is `3`
- **WHEN** an Ultrafast request uses 200,000 input and one million output tokens
- **THEN** its token cost is `$31.20`

#### Scenario: GPT-6.2 Sol Ultrafast uses long-context rates

- **GIVEN** GPT-6.2 Sol long-context input/output rates are `4 / 15` USD per million tokens above 272,000 input tokens
- **WHEN** an Ultrafast request uses 300,000 input and 100,000 output tokens
- **THEN** its token cost is `$8.10`

#### Scenario: Versioned GPT-6 alias resolves to its canonical entry

- **WHEN** the requested model is `gpt-6.2-astra-2026-11-18`
- **THEN** cost accounting resolves it to the `gpt-6.2-astra` price entry
