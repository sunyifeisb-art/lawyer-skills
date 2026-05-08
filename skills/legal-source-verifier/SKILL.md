---
name: legal-source-verifier
description: "Verify citations, statute links, attachments, and source authenticity in user-provided legal documents, rubrics, answers, and review materials. Use when a document contains links, article citations, attachment references, legal database citations, or source claims that must be checked for: (1) accessibility, (2) whether the link is official, (3) whether the linked statute/article content actually matches the claim, (4) whether referenced attachments or codex excerpts really contain the cited content, and (5) whether data sources are missing, suspicious, or 挂羊头卖狗肉."
---

# Legal Source Verifier

## Overview

Use this skill to audit whether a legal document's cited links, statutes, attachments, and source claims are real, accessible, official, and textually consistent with what the document says.

Prefer **web-content-fetcher** for readable link extraction. Fall back to `browser` when the page needs rendering, redirects oddly, or readable extraction is incomplete.

Read `references/verification-checklist.md` before starting the first real audit run.

## Hard Rules

1. Do not trust the document's description of a source without opening the source.
2. If a rubric cites a statute link, open the link and verify the exact article text.
3. If the document says "见附件/法典/第X页/第X条", locate that exact content in the cited file or mark it as missing/mismatched.
4. If the source is non-official but the document presents it as official, mark it as suspicious.
5. If the page is accessible but the cited article number or wording does not match, mark it as **错误**.
6. If the link or attachment cannot be opened, do not guess; mark **错误** or **缺失**.
7. For statute verification, prefer official Chinese sources when available. If an unofficial source is used, explicitly note that.

## Workflow

### Step 1: Extract all verification targets

From the user-provided material, build a verification list with these categories:
- external links
- statute citations
- attachment references
- internal codex/document references
- data-source claims

Normalize each item into:
- `claim_text`
- `source_type`
- `claimed_source`
- `claimed_article_or_location`
- `verification_goal`

### Step 2: Check link accessibility and destination fidelity

For every link:
- open it
- check whether it loads successfully
- check whether it redirects
- check whether the final page title/content matches what the document claims

Mark the result:
- **正常**: opens and matches
- **存疑**: opens but identity/content/source quality is unclear
- **错误**: dead link, wrong page, wrong content, deceptive destination
- **缺失**: source was claimed but not actually provided

### Step 3: Check whether the source is official

For every legal or policy source, determine whether it is official.

Use this priority:
1. 国家法律法规数据库 / 全国人大 / 中国政府网 / 最高法 / 部委官网 / 地方法院官网
2. government-backed mirrors or authoritative institutional databases
3. commercial/legal content aggregators
4. blogs, news, forum posts, commentary pages

If the document treats a non-official source as official, mark **存疑** or **错误** depending on severity.

### Step 4: Verify statute/article accuracy

When the document cites a law, regulation, judicial interpretation, or article number:
- verify the law name is correct
- verify the cited article number exists
- verify the linked page actually contains that article
- verify the quoted or paraphrased content matches the real text
- verify the cited page is the correct version/source when version sensitivity matters

If any of these fail, mark **错误**.

For article checks, do not stop at page title. Scroll/search until the exact article appears, or conclude that it does not.

### Step 5: Verify attachments, codex excerpts, and internal references

When the document says an attachment, appendix, codex, or uploaded material contains something:
- open the file
- locate the claimed page/section/article
- confirm whether that content really exists

Common failure modes:
- attachment missing
- wrong attachment
- claimed section not present
- page number mismatch
- cited text not actually in the file

### Step 6: Check for missing or suspicious data sources

Flag these situations:
- a factual/legal claim has no source at all
- source is cited but inaccessible
- source is accessible but unrelated
- a news/article page is presented as if it were the statute itself
- a secondary interpretation is presented as primary law text

### Step 7: Produce a concise audit report

For every problematic item, output in this structure:
- 引用内容
- 原文声称
- 实际核验结果
- 问题类型
- 结论标签（正常 / 存疑 / 错误 / 缺失）
- 最小修改建议

## Output Rules

Keep the report crisp. Do not write long essays.

Preferred ordering:
1. high-severity wrong citations
2. fake/deceptive/misaligned links
3. missing attachments or unsupported references
4. non-official or weak sources

When checking statutes, quote only the minimum necessary text to prove the mismatch.

## Special Notes for Rubric / QC Tasks

When auditing rubrics, always check whether the rubric's own evidence standard is satisfied:
- Is the cited source reachable?
- Is it official or merely commentary?
- Does it contain the exact article/content claimed?
- Does the attachment actually support the criterion?

Do not accept "close enough" when the rubric claims a specific statute/article.
