# Project Profile

Repository: `microsoft/presidio`

URL: https://github.com/microsoft/presidio

Homepage: https://microsoft.github.io/presidio

Snapshot time: 2026-04-29

GitHub signal at scan:

- Stars: 7,883
- Forks: 1,022
- Primary language: Python
- License: MIT
- Updated: 2026-04-29

Project description:

Open-source framework for detecting, redacting, masking, and anonymizing sensitive data across text, images, and structured data. It supports NLP, pattern matching, and customizable pipelines.

Topics observed:

- pii
- privacy
- data-anonymization
- data-masking
- de-identification
- data-redaction
- image-redactor
- named-entity-recognition
- sensitive-data
- spacy
- anonymization

Main modules:

- `presidio-analyzer`
- `presidio-anonymizer`
- `presidio-image-redactor`
- `presidio-structured`
- `presidio-cli`

Useful docs:

- `README.MD`
- `docs/installation.md`
- `docs/getting_started/getting_started_text.md`
- `docs/getting_started/getting_started_structured.md`
- `docs/text_anonymization.md`
- `docs/supported_entities.md`
- `presidio-cli/README.md`

Known caveats:

- Automated detection does not guarantee that all sensitive information is found.
- Structured data support is alpha.
- Language/model quality, custom identifiers, and domain-specific formats require local evaluation.
