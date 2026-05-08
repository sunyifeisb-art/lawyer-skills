#!/usr/bin/env python3
"""
法学论文引文流水线（内置版）
- CrossRef 按题名检索
- DOI -> BibTeX
- 去重、按年份排序
- 基础校验报告
仅使用 Python 标准库，避免额外依赖。
"""

from __future__ import annotations
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from typing import Dict, List


def http_get_json(url: str, timeout: int = 30) -> Dict:
    req = urllib.request.Request(url, headers={"User-Agent": "legal-thesis-ideation/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="ignore"))


def http_get_text(url: str, headers: Dict[str, str], timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="ignore")


def search_crossref(query: str, rows: int) -> List[Dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.crossref.org/works?query.title={q}&rows={rows}&sort=relevance"
    data = http_get_json(url)
    items = data.get("message", {}).get("items", [])
    out = []
    for it in items:
        doi = it.get("DOI")
        title = (it.get("title") or [""])[0].strip()
        if not doi or not title:
            continue
        year = ""
        for fld in ("published-print", "published-online", "issued", "created"):
            dp = it.get(fld, {}).get("date-parts", [])
            if dp and dp[0]:
                year = str(dp[0][0])
                break
        out.append({"doi": doi, "title": title, "year": year})
    # 按 DOI 去重
    seen = set()
    unique = []
    for x in out:
        if x["doi"] in seen:
            continue
        seen.add(x["doi"])
        unique.append(x)
    return unique


def doi_to_bibtex(doi: str) -> str:
    url = f"https://doi.org/{doi}"
    txt = http_get_text(
        url,
        headers={
            "Accept": "application/x-bibtex",
            "User-Agent": "legal-thesis-ideation/1.0",
        },
    ).strip()
    # 兼容部分来源的 @data
    if txt.startswith("@data{"):
        txt = txt.replace("@data{", "@misc{", 1)
    # 规范为以换行+}结尾，便于后续解析
    txt = re.sub(r"\s+}\s*$", "\n}", txt)
    return txt


def parse_entry_basic(entry: str) -> Dict:
    t = ""
    k = ""
    m = re.match(r"@([a-zA-Z]+)\{([^,]+),", entry)
    if m:
        t = m.group(1).lower().strip()
        k = m.group(2).strip()
    doi_m = re.search(r"\bdoi\s*=\s*[\{\"]([^\}\"]+)[\}\"]", entry, flags=re.I)
    year_m = re.search(r"\byear\s*=\s*[\{\"]([^\}\"]+)[\}\"]", entry, flags=re.I)
    title_m = re.search(r"\btitle\s*=\s*[\{\"]([^\}\"]+)[\}\"]", entry, flags=re.I)
    return {
        "type": t,
        "key": k,
        "doi": (doi_m.group(1).strip() if doi_m else ""),
        "year": (year_m.group(1).strip() if year_m else ""),
        "title": (title_m.group(1).strip() if title_m else ""),
        "raw": entry,
    }


def dedupe_and_sort(entries: List[str]) -> List[str]:
    parsed = [parse_entry_basic(e) for e in entries if e.strip()]
    seen_doi = set()
    seen_key = set()
    kept = []
    for p in parsed:
        d = p["doi"].lower()
        k = p["key"].lower()
        if d and d in seen_doi:
            continue
        if k and k in seen_key:
            continue
        if d:
            seen_doi.add(d)
        if k:
            seen_key.add(k)
        kept.append(p)

    def year_key(x: Dict):
        y = x["year"]
        return int(y) if y.isdigit() else -1

    kept.sort(key=year_key, reverse=True)
    return [x["raw"] for x in kept]


def validate(entries: List[str]) -> Dict:
    errors = []
    warnings = []
    for e in entries:
        p = parse_entry_basic(e)
        key = p["key"] or "<unknown>"
        # 必要字段粗校验
        for f in ("title", "year"):
            if not p[f]:
                errors.append({"entry": key, "type": "missing_field", "field": f})
        if p["year"] and (not p["year"].isdigit() or len(p["year"]) != 4):
            warnings.append({"entry": key, "type": "year_format", "value": p["year"]})
        if p["doi"] and not p["doi"].startswith("10."):
            warnings.append({"entry": key, "type": "doi_format", "value": p["doi"]})
    return {
        "total_entries": len(entries),
        "errors": errors,
        "warnings": warnings,
        "valid_entries": len(entries) - len(errors),
    }


def main():
    ap = argparse.ArgumentParser(description="法学论文引文流水线（CrossRef+BibTeX）")
    ap.add_argument("--query", required=True, help="检索关键词，如：算法行政 说明义务")
    ap.add_argument("--rows", type=int, default=20, help="检索条数（默认20）")
    ap.add_argument("--top", type=int, default=10, help="导出前N条（默认10）")
    ap.add_argument("--out-dir", default=".", help="输出目录")
    ap.add_argument("--prefix", default="引文库", help="输出文件前缀")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    try:
        items = search_crossref(args.query, args.rows)
    except Exception as e:
        print(f"[ERROR] 检索失败: {e}", file=sys.stderr)
        sys.exit(1)

    top_items = items[: max(1, args.top)]
    dois = [x["doi"] for x in top_items]

    entries = []
    failed = []
    for doi in dois:
        try:
            entries.append(doi_to_bibtex(doi))
        except Exception:
            failed.append(doi)

    entries = dedupe_and_sort(entries)
    report = validate(entries)
    report["query"] = args.query
    report["failed_dois"] = failed

    base = os.path.join(args.out_dir, args.prefix)
    p_json = f"{base}_检索结果.json"
    p_doi = f"{base}_dois.txt"
    p_bib = f"{base}_clean.bib"
    p_rep = f"{base}_validation.json"

    with open(p_json, "w", encoding="utf-8") as f:
        json.dump(top_items, f, ensure_ascii=False, indent=2)
    with open(p_doi, "w", encoding="utf-8") as f:
        f.write("\n".join(dois))
    with open(p_bib, "w", encoding="utf-8") as f:
        f.write("\n\n".join(entries) + ("\n" if entries else ""))
    with open(p_rep, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(p_json)
    print(p_doi)
    print(p_bib)
    print(p_rep)


if __name__ == "__main__":
    main()
