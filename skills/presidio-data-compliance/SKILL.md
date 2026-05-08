---
name: presidio-data-compliance
version: "0.1.0"
description: >
  Use Microsoft Presidio for data-compliance engineering: detect PII/PHI and other sensitive
  entities in text, files, tables, JSON, images, and service payloads; anonymize or redact
  findings; tune recognizers and operators; run Presidio through Python packages, CLI, Docker,
  or REST services. Trigger when the user asks for PII detection, data masking, de-identification,
  anonymization, privacy guardrails, sensitive-data scanning, GDPR/HIPAA-style preprocessing,
  or compliance checks before sending data to an AI system.
---

# Presidio Data Compliance

Use this skill when the task is to find, mask, redact, anonymize, or govern sensitive data before storage, sharing, review, or AI processing.

Presidio is a Python-based open-source framework from Microsoft for detecting and de-identifying PII in text, images, and structured data. It is useful as a practical privacy layer in data-compliance workflows, especially when a document review, RAG pipeline, upload service, dataset export, or browser extension must avoid leaking personal data.

## When To Use

- Scan text, documents, logs, JSON, tables, or source files for PII.
- Mask, redact, replace, hash, encrypt, or pseudonymize detected entities.
- Add a pre-processing privacy guardrail before LLM calls.
- Build a compliance review step that reports detected sensitive data and remediation actions.
- Customize recognizers for local IDs, business identifiers, policy-specific terms, or Chinese/industry-specific entity patterns.
- Run Presidio as Python code, CLI, Docker services, or HTTP APIs.

Do not treat Presidio as a complete compliance program. It helps detect and transform sensitive data, but it does not guarantee that all sensitive information is found. Keep legal review, access control, logging, retention, and human sampling in the wider workflow.

## Core Components

- **Analyzer**: detects PII entities using recognizers, regex, checksums, NER, context, and optional external models.
- **Anonymizer**: transforms detected entities with operators such as replace, redact, mask, hash, or encrypt.
- **Image Redactor**: detects text in images and redacts sensitive regions.
- **Structured**: applies detection and anonymization to Pandas DataFrames, SQL-like tables, and semi-structured data. This package is alpha, so flag stability risk.
- **CLI**: scans files and directories for PII findings.
- **Docker/REST**: runs analyzer, anonymizer, and image redactor as services.

## Standard Workflow

1. Identify the data surface: free text, file tree, table, JSON, image, or API payload.
2. Pick runtime: Python library for pipelines, CLI for repository/file scanning, Docker/REST for services.
3. Install the smallest required packages and language models.
4. Analyze data and capture entity type, span, score, and context.
5. Choose anonymization operators per entity type.
6. Produce both a sanitized output and an audit summary of what was changed.
7. State residual risk: false negatives, false positives, unsupported languages, domain-specific identifiers, or model drift.

## Quick Commands

Install text analysis and anonymization with the default spaCy engine:

```bash
python -m pip install presidio-analyzer presidio-anonymizer
python -m spacy download en_core_web_lg
```

Install and run the CLI:

```bash
python -m pip install presidio-cli
python -m spacy download en_core_web_lg
presidio --help
```

Run analyzer and anonymizer as local Docker services:

```bash
docker run -d -p 5002:3000 mcr.microsoft.com/presidio-analyzer:latest
docker run -d -p 5001:3000 mcr.microsoft.com/presidio-anonymizer:latest
```

Analyze a text payload through the REST service:

```bash
curl -X POST http://localhost:5002/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"My phone number is 555-123-4567.","language":"en"}'
```

## Common Python Pattern

```python
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

text = "My phone number is 212-555-5555"

analyzer = AnalyzerEngine()
results = analyzer.analyze(
    text=text,
    entities=["PHONE_NUMBER"],
    language="en",
)

anonymizer = AnonymizerEngine()
sanitized = anonymizer.anonymize(
    text=text,
    analyzer_results=results,
)

print(sanitized.text)
```

## Output Shape For Compliance Work

When reporting a scan, use a practical compliance format:

```text
Data surface: <text/table/json/image/files>
Runtime: Python / CLI / Docker
Detected entities: EMAIL_ADDRESS, PHONE_NUMBER, PERSON, CREDIT_CARD
Actions: redact PHONE_NUMBER, replace PERSON, hash EMAIL_ADDRESS
Sanitized output: produced / not produced
Residual risk: unsupported language, low-confidence entity, custom ID not covered
Evidence: command, file path, score summary
```

## Guides

- `guides/01-installation.md`: install Presidio for Python, CLI, Docker, image redaction, and structured data.
- `guides/02-quickstart.md`: run the common compliance flows.
- `troubleshooting.md`: fix language models, Docker ports, false positives, false negatives, and structured-data caveats.

## Source And Fit

This skill was distilled from `microsoft/presidio`, selected from a GitHub scan of data-compliance-adjacent projects. See `references/candidate-scan.md` for selection notes and `references/project-profile.md` for the project snapshot.
