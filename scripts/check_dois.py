"""Check that every DOI linked in README.md is registered with Crossref.

Publisher sites often block automated link checkers, so DOIs are verified
against the Crossref API instead.  Usage: python scripts/check_dois.py
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

text = open("README.md", encoding="utf-8").read()
dois = sorted({urllib.parse.unquote(d) for d in re.findall(r"https://doi\.org/([^)\s]+)", text)})
failed = []
for doi in dois:
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi),
                                 headers={"User-Agent": "awesome-management-research link check"})
    try:
        title = json.load(urllib.request.urlopen(req, timeout=30))["message"]["title"][0]
        print(f"ok   {doi}  {title[:80]}")
    except Exception as e:  # noqa: BLE001 - report any failure
        print(f"FAIL {doi}  {e}")
        failed.append(doi)
    time.sleep(0.2)
print(f"\n{len(dois) - len(failed)} of {len(dois)} DOIs found on Crossref")
sys.exit(1 if failed else 0)
