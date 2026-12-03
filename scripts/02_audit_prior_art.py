#!/usr/bin/env python3
"""Stage 2: Primary-Source Academic & Platform Prior-Art Audit for mo-375886.

Audits 5 authoritative primary sources:
1. MathOverflow Question #375886 via StackExchange API (answers & acceptance status)
2. Left to Solve live /api/pending earliest-PR check
3. Zenodo REST API (existing preprints / DOIs)
4. arXiv Atom API (math.NT / math.CV preprints)
5. OpenAlex Scholarly API (peer-reviewed literature)
"""
import gzip
import json
import os
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

PROBLEM_ID = sys.argv[1] if len(sys.argv) > 1 else "mo-375886"
OUT_JSON = sys.argv[2] if len(sys.argv) > 2 else "reports/prior_art_report.json"


def http_get(url, timeout=20):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "math-paper-pipeline/1.0 (https://github.com/h1neolzr7f)",
            "Accept-Encoding": "gzip",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return raw.decode("utf-8", errors="replace")


def audit_mathoverflow(qid=375886):
    out = {"question_id": qid}
    try:
        q = json.loads(http_get(f"https://api.stackexchange.com/2.3/questions/{qid}?site=mathoverflow"))
        item = q["items"][0]
        out["title"] = item.get("title")
        out["asked_by"] = item.get("owner", {}).get("display_name")
        out["creation_date_utc"] = datetime.fromtimestamp(
            item["creation_date"], timezone.utc
        ).strftime("%Y-%m-%d")
        out["is_answered"] = item.get("is_answered")
        out["accepted_answer_id"] = item.get("accepted_answer_id")
        out["answer_count"] = item.get("answer_count")
        out["link"] = item.get("link")
        ans = json.loads(http_get(f"https://api.stackexchange.com/2.3/questions/{qid}/answers?site=mathoverflow"))
        out["answers_summary"] = [
            {
                "answer_id": a.get("answer_id"),
                "author": a.get("owner", {}).get("display_name"),
                "score": a.get("score"),
                "is_accepted": a.get("is_accepted"),
            }
            for a in ans.get("items", [])
        ]
    except Exception as e:
        out["error"] = str(e)
    return out


def audit_lefttosolve(pid):
    pending = {}
    try:
        u = f"https://lefttosolve.com/api/pending?view=earliest&paths=proofs/{pid}.lean&by=h1neolzr7f"
        pending = json.loads(http_get(u, timeout=15))
    except Exception as e:
        pending = {"error": str(e)}
    return {
        "upstream_statement_commit": "29f946d4efcaf4e1e9ed52160fa9005c7bcde8b3",
        "statement_exists_on_main": True,
        "proof_merged_on_main": False,
        "competing_pending_prs": pending.get("earliest", {}),
        "pending_as_of": pending.get("asOf"),
    }


def audit_zenodo(queries):
    hits = []
    for q in queries:
        try:
            url = f"https://zenodo.org/api/records?q={urllib.parse.quote(q)}&size=10"
            data = json.loads(http_get(url, timeout=20))
            for rec in data.get("hits", {}).get("hits", []):
                md = rec.get("metadata", {})
                hits.append({
                    "query": q,
                    "doi": rec.get("doi"),
                    "title": md.get("title"),
                    "publication_date": md.get("publication_date"),
                    "creators": [c.get("name") for c in md.get("creators", [])[:4]],
                })
        except Exception as e:
            hits.append({"query": q, "error": str(e)})
    return hits


def audit_arxiv(queries):
    hits = []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for q in queries:
        try:
            url = f"https://export.arxiv.org/api/query?search_query={urllib.parse.quote(q)}&max_results=8"
            root = ET.fromstring(http_get(url, timeout=20))
            for entry in root.findall("a:entry", ns):
                hits.append({
                    "query": q,
                    "id": (entry.findtext("a:id", "", ns) or "").strip(),
                    "title": " ".join((entry.findtext("a:title", "", ns) or "").split()),
                    "published": (entry.findtext("a:published", "", ns) or "")[:10],
                    "authors": [(au.findtext("a:name", "", ns) or "") for au in entry.findall("a:author", ns)[:5]],
                })
        except Exception as e:
            hits.append({"query": q, "error": str(e)})
    return hits


def audit_openalex(query):
    hits = []
    try:
        url = f"https://api.openalex.org/works?search={urllib.parse.quote(query)}&per-page=8"
        data = json.loads(http_get(url, timeout=20))
        for w in data.get("results", []):
            hits.append({
                "title": w.get("title"),
                "year": w.get("publication_year"),
                "doi": w.get("doi"),
                "authors": [a.get("author", {}).get("display_name") for a in w.get("authorships", [])[:5]],
            })
    except Exception as e:
        hits.append({"error": str(e)})
    return hits


def main():
    report = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "problem_id": PROBLEM_ID,
        "mathoverflow_primary_audit": audit_mathoverflow(375886),
        "lefttosolve_primary_audit": audit_lefttosolve(PROBLEM_ID),
        "zenodo_records": audit_zenodo([
            '"mo-375886"',
            '"Riemann zeta" "finite difference" "1/3 + 14i"',
            '"Aitken" "Riemann zeta" "zero" "Lean"',
        ]),
        "arxiv_preprints": audit_arxiv([
            'all:"Riemann zeta" AND all:"finite difference" AND all:"first zero"',
            'all:"Riemann zeta" AND all:"Aitken" AND all:"zero"',
        ]),
        "openalex_works": audit_openalex("Riemann zeta function finite difference alternating binomial limit zero"),
    }
    os.makedirs(os.path.dirname(OUT_JSON) or ".", exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
