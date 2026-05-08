# Quickstart

This guide covers the most useful Presidio flows for data-compliance work.

## Flow 1: Detect And Anonymize Text In Python

Use this for upload preprocessing, RAG input filtering, chat logs, document chunks, and report exports.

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

print(results)
print(sanitized.text)
```

Expected result:

- `results` contains one or more recognizer results.
- The sanitized text replaces the detected phone number.

Compliance notes:

- Store the original only where retention policy allows it.
- Store entity type and score summary separately from raw PII where possible.
- Treat low-confidence detections as review candidates instead of silently dropping them.

## Flow 2: Run Analyzer And Anonymizer Through Docker APIs

Start services:

```bash
docker run -d -p 5002:3000 mcr.microsoft.com/presidio-analyzer:latest
docker run -d -p 5001:3000 mcr.microsoft.com/presidio-anonymizer:latest
```

Analyze:

```bash
curl -X POST http://localhost:5002/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "text": "My phone number is 555-123-4567.",
    "language": "en"
  }'
```

Anonymize with a replacement operator:

```bash
curl -X POST http://localhost:5001/anonymize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "My phone number is 555-123-4567",
    "anonymizers": {
      "PHONE_NUMBER": {
        "type": "replace",
        "new_value": "--Redacted phone number--"
      }
    },
    "analyzer_results": [
      {
        "start": 19,
        "end": 31,
        "score": 0.95,
        "entity_type": "PHONE_NUMBER"
      }
    ]
  }'
```

Expected result:

- Analyzer returns JSON spans with entity type, start, end, and score.
- Anonymizer returns transformed text.

## Flow 3: Scan Files With Presidio CLI

Create a local scan config:

```yaml
---
language: en
ignore: |
  .git
  *.cfg
entities:
  - PERSON
  - CREDIT_CARD
  - EMAIL_ADDRESS
```

Run a repository or folder scan:

```bash
presidio -c .presidiocli .
```

Use parsable output for automation:

```bash
presidio -d "entities:
  - PERSON" -f parsable tests/conftest.py
```

Use GitHub Actions output format in CI:

```bash
presidio -d "entities:
  - PERSON" -f github tests/conftest.py
```

Compliance notes:

- Ignore vendored dependencies and generated files first.
- Allow-list known safe tokens to avoid noisy reports.
- Do not auto-redact source code without review; scan findings should become a remediation queue.

## Flow 4: Anonymize Structured Data

Use this when working with DataFrames or JSON-like records.

```python
import pandas as pd
from faker import Faker
from presidio_structured import StructuredEngine, PandasAnalysisBuilder
from presidio_anonymizer.entities import OperatorConfig

pandas_engine = StructuredEngine()
sample_df = pd.DataFrame({
    "name": ["John Doe", "Jane Smith"],
    "email": ["john.doe@example.com", "jane.smith@example.com"],
})

tabular_analysis = PandasAnalysisBuilder().generate_analysis(sample_df)

fake = Faker()
operators = {
    "PERSON": OperatorConfig("replace", {"new_value": "REDACTED"}),
    "EMAIL_ADDRESS": OperatorConfig("custom", {"lambda": lambda x: fake.safe_email()}),
}

anonymized_df = pandas_engine.anonymize(
    sample_df,
    tabular_analysis,
    operators=operators,
)

print(anonymized_df)
```

Compliance notes:

- Structured support is alpha, so pin versions and regression-test schema changes.
- Verify that generated replacements preserve downstream format constraints.
- Keep a separate policy for reversible vs irreversible transformations.

## Flow 5: Choose Operators

Common operator choices:

- `redact`: remove sensitive value entirely.
- `replace`: replace with fixed text such as `[EMAIL_ADDRESS]`.
- `mask`: partially hide the value.
- `hash`: create a deterministic irreversible token.
- `encrypt`: enable later deanonymization with the same key.

Decision rule:

- Use redact or replace for public outputs.
- Use hash for joins where raw values are not needed.
- Use encrypt only when there is a controlled operational need to reverse the transformation.

## Completion Checklist

- The target data surface is identified.
- The entity list is explicit.
- The anonymization operator is explicit per entity type.
- The output contains sanitized data and an audit summary.
- False positive and false negative risks are documented.
- Custom recognizers are planned for local IDs or domain terms.
