# Candidate Scan

Date: 2026-04-29

Goal: find a strong GitHub project to distill for data-compliance work.

## Shortlist

| Repository | Stars at scan | Fit | Notes |
| --- | ---: | --- | --- |
| `open-metadata/OpenMetadata` | 13,714 | Data governance platform | Strongest star count in the governance bucket; broad platform for metadata, lineage, quality, data contracts, and observability. Best for platform governance, heavier than a focused compliance utility. |
| `datahub-project/datahub` | 11,854 | Metadata and governance platform | Mature context platform for data and AI stacks. Good for catalog/governance, but less direct for PII detection and masking. |
| `microsoft/presidio` | 7,883 | PII detection and anonymization | Best direct fit for data-compliance engineering: sensitive-data detection, redaction, masking, de-identification, image redaction, structured data, CLI, Docker, REST services. |
| `OpenLineage/OpenLineage` | 2,426 | Lineage metadata standard | Useful for auditability and lineage, but not a complete compliance workflow by itself. |
| `apache/ranger` | 1,042 | Data access control and audit | Strong in Hadoop/security governance environments; less suitable for lightweight skill usage. |
| `Privado-Inc/privado` | 640 | Privacy static analysis | Interesting privacy-by-design and data-flow scanner; lower star count and narrower app/code scanning focus. |

## Selection

Selected: `microsoft/presidio`

Reasons:

- Directly maps to data-compliance execution: identify PII/PHI, redact, mask, anonymize, scan files, expose APIs.
- Strong GitHub signal: 7,883 stars and 1,022 forks at scan time.
- MIT license and active update on 2026-04-29.
- Clear docs, packages, Docker images, CLI, and examples make it highly skill-friendly.
- Fits the user's existing compliance-review product direction as a privacy preprocessing/enrichment layer rather than a separate metadata platform.

Good future candidates:

- `open-metadata/OpenMetadata` if the next need is governance catalog, lineage, data quality, and data contracts.
- `datahub-project/datahub` if the next need is enterprise metadata context for AI/data assets.
- `Privado-Inc/privado` if the next need is code-level privacy data-flow scanning.

Sources:

- https://github.com/microsoft/presidio
- https://github.com/open-metadata/OpenMetadata
- https://github.com/datahub-project/datahub
- https://github.com/OpenLineage/OpenLineage
- https://github.com/apache/ranger
- https://github.com/Privado-Inc/privado
