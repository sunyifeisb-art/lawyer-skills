# Troubleshooting

## spaCy model is missing

**Symptom**: `AnalyzerEngine()` fails during initialization or complains about missing language models.

**Cause**: The default analyzer engine expects a spaCy model such as `en_core_web_lg`.

**Fix**:

```bash
python -m spacy download en_core_web_lg
```

For transformers setups:

```bash
python -m spacy download en_core_web_sm
```

## Docker service does not respond

**Symptom**: `curl http://localhost:5002/analyze` fails or times out.

**Likely causes**:

- Container is not running.
- Port `5002` or `5001` is already in use.
- Request body is not valid JSON.

**Fix**:

```bash
docker ps
docker logs <container-id>
```

Restart with another host port if needed:

```bash
docker run -d -p 5102:3000 mcr.microsoft.com/presidio-analyzer:latest
```

## Too many false positives

**Symptom**: Common words, test strings, or known safe values are flagged as PII.

**Fixes**:

- Restrict `entities` to the entity types relevant to the policy.
- Add an allow-list for known safe tokens in CLI config.
- Raise confidence thresholds in code or service configuration where appropriate.
- Use context words and custom recognizers instead of broad regex-only detection.

Do not simply disable a whole entity type if the workflow is legally required to catch it.

## Sensitive values are missed

**Symptom**: Business-specific identifiers, local ID formats, or non-English patterns are not detected.

**Fixes**:

- Add custom recognizers for local formats.
- Include context words around the identifier.
- Test with a labeled sample set.
- Consider external PII detectors or transformer recognizers where default spaCy is weak.

Report this as residual compliance risk until sample-based evaluation passes.

## Structured data anonymization changes column semantics

**Symptom**: Downstream joins, validation rules, or dashboards break after anonymization.

**Cause**: Replacement values may not preserve format, uniqueness, or referential integrity.

**Fixes**:

- Use deterministic hash or tokenization where joins are required.
- Use Faker/custom operators only where synthetic value format is acceptable.
- Test schema constraints after anonymization.
- Document whether the operation is reversible.

## Image redaction finds no text

**Symptom**: Image redactor produces little or no redaction on screenshots or scanned documents.

**Likely causes**:

- OCR engine is missing.
- Image resolution is too low.
- Text is rotated, blurred, or low contrast.

**Fixes**:

```bash
brew install tesseract
```

Then retry with higher-resolution input or preprocessing such as deskewing and contrast adjustment.

## Compliance team asks whether Presidio is sufficient by itself

**Answer**: No. Presidio is a detection and de-identification layer. A complete compliance workflow still needs policy mapping, access control, retention rules, audit logs, human review, legal interpretation, and post-processing validation.

Use Presidio output as evidence and remediation input, not as the final legal conclusion.
