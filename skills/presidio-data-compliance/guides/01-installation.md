# Installation

Use the smallest Presidio install that matches the data surface.

## Text PII Detection And Anonymization

Use this for most document, payload, chat, export, and RAG-preprocessing workflows.

```bash
python -m pip install presidio-analyzer presidio-anonymizer
python -m spacy download en_core_web_lg
```

Expected result:

- `presidio_analyzer` imports successfully.
- `presidio_anonymizer` imports successfully.
- spaCy has the English model needed by the default analyzer engine.

Verification:

```bash
python - <<'PY'
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
print(AnalyzerEngine.__name__)
print(AnonymizerEngine.__name__)
PY
```

## Transformers NLP Engine

Use this when default spaCy recognition is not enough and transformer-based NER is acceptable for the runtime cost.

```bash
python -m pip install "presidio-analyzer[transformers]" presidio-anonymizer
python -m spacy download en_core_web_sm
```

Notes:

- Presidio still uses spaCy for tokenization, lemmas, and related capabilities.
- Transformer models may download lazily on first use.
- Preload models in controlled environments where runtime downloads are not allowed.

## Presidio CLI

Use this for scanning file trees, source repositories, config exports, and quick local audits.

```bash
python -m pip install presidio-cli
python -m spacy download en_core_web_lg
presidio --help
```

The CLI reads `.presidiocli` from the current directory by default. Use YAML to set language, entities, ignored paths, and allowed tokens.

Example `.presidiocli`:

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
allow:
  - "approved@example.com"
```

## Docker Services

Use Docker when another service needs REST endpoints instead of importing Python packages.

```bash
docker run -d -p 5002:3000 mcr.microsoft.com/presidio-analyzer:latest
docker run -d -p 5001:3000 mcr.microsoft.com/presidio-anonymizer:latest
```

Optional image redaction service:

```bash
docker run -d -p 5003:3000 mcr.microsoft.com/presidio-image-redactor:latest
```

Expected result:

- Analyzer is reachable at `http://localhost:5002`.
- Anonymizer is reachable at `http://localhost:5001`.
- Image redactor is reachable at `http://localhost:5003` if installed.

## Image Redaction

Use this for screenshots, scanned forms, PDF-rendered images, or uploaded pictures.

```bash
python -m pip install presidio-image-redactor
python -m spacy download en_core_web_lg
```

Install a Tesseract OCR engine separately. On macOS with Homebrew:

```bash
brew install tesseract
```

## Structured And Semi-Structured Data

Use this for Pandas DataFrames, SQL-like tables, and JSON-like workflows.

```bash
python -m pip install presidio-structured presidio-analyzer presidio-anonymizer faker pandas
python -m spacy download en_core_web_lg
```

Important caveat:

Presidio Structured is marked alpha in the project documentation. For production compliance workflows, keep regression tests and human review around schema mapping and anonymization policies.

## From Source

Use this when patching Presidio or validating behavior against the current repository.

```bash
git clone https://github.com/microsoft/presidio.git
cd presidio
docker-compose up --build
```

For a single service:

```bash
docker build ./presidio-anonymizer -t presidio/presidio-anonymizer
docker run -d -p 5001:5001 presidio/presidio-anonymizer
```

## Completion Checklist

- Python version is 3.10, 3.11, 3.12, or 3.13.
- Required package imports work.
- Required spaCy model is installed.
- Docker ports do not conflict if using services.
- OCR engine is installed before image redaction.
- Structured package alpha status is documented if used.
