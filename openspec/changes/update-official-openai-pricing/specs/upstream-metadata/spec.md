## ADDED Requirements

### Requirement: Official OpenAI frontier prices are authoritative

For GPT-5.6 and GPT-6 family models explicitly maintained from OpenAI's
official API pricing documentation, the service SHALL use those documented
standard, cached-input, output, Fast, Flex, long-context, and Ultrafast rates
as the authoritative active catalog entries. Runtime refreshes, persisted
caches, bundled snapshots, models.dev, and LiteLLM MUST NOT replace a
maintained official entry with a conflicting value. Third-party catalogs MAY
continue to supply validated models and compatible fields that are not in the
maintained official set. Generated snapshots SHALL identify the official
OpenAI pricing documentation as a source.

#### Scenario: Third-party refresh conflicts with an official price

- **GIVEN** the maintained official catalog defines GPT-6.2 Sol pricing
- **WHEN** a runtime refresh supplies conflicting GPT-6.2 Sol rates
- **THEN** the active catalog retains the official GPT-6.2 Sol entry
- **AND** validated unrelated models from the refresh remain available

#### Scenario: Offline startup recognizes a maintained frontier model

- **WHEN** CodexLB starts without access to public pricing catalogs
- **THEN** GPT-6.2 Astra, GPT-6.2 Sol, and GPT-6.1 Terra remain priced from the maintained official fallback
