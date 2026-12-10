"""Validate canonical, robots, sitemap and JSON-LD consistency across the built site.

Usage: python3 scripts/check_seo.py [--report report.md]   (run after `npm run build` in web/)

Checks every HTML page in web/dist:
  - at most one canonical; indexable pages have a self-referencing absolute https://www canonical
  - robots meta present; sitemap lists exactly the indexable pages (no redirects, no noindex)
  - every sitemap URL is a built page on the preferred host, with a lastmod
  - blog posts: BlogPosting mainEntityOfPage matches the canonical; title and description set
Exits non-zero on any failure. --report writes the URL | Canonical | Sitemap | Robots | Status table.
"""
import json
import re
import sys
from pathlib import Path

SITE = "https://www.freellm.site"
DIST = Path(__file__).resolve().parent.parent / "web" / "dist"


def attr(tag, name):
    m = re.search(rf'{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def main(argv):
    sitemap = DIST / "sitemap-0.xml"
    xml = sitemap.read_text()
    entries = re.findall(r"<url><loc>([^<]+)</loc>(?:<lastmod>([^<]+)</lastmod>)?", xml)
    in_sitemap = {loc for loc, _ in entries}
    errors, rows = [], []

    for loc, lastmod in entries:
        if not loc.startswith(SITE + "/") or not loc.endswith("/"):
            errors.append(f"sitemap: non-preferred URL {loc}")
        if not lastmod:
            errors.append(f"sitemap: no lastmod for {loc}")
        if not (DIST / loc[len(SITE) + 1:] / "index.html").exists():
            errors.append(f"sitemap: {loc} has no built page")

    for page in sorted(DIST.rglob("index.html")):
        rel = page.parent.relative_to(DIST).as_posix()
        url = f"{SITE}/" if rel == "." else f"{SITE}/{rel}/"
        html = page.read_text()
        canon_tags = re.findall(r'<link rel="canonical"[^>]*>', html)
        robots_tag = re.search(r'<meta name="robots"[^>]*>', html)
        robots = attr(robots_tag.group(0), "content") if robots_tag else None
        is_redirect = 'http-equiv="refresh"' in html
        indexable = robots is not None and "noindex" not in robots and not is_redirect
        canonical = attr(canon_tags[0], "href") if canon_tags else None
        problems = []

        if len(canon_tags) > 1:
            problems.append("multiple canonicals")
        if robots is None:
            problems.append("no robots meta")
        if indexable:
            if canonical != url:
                problems.append(f"canonical {canonical} != {url}")
            if url not in in_sitemap:
                problems.append("indexable but missing from sitemap")
            if not re.search(r"<title>[^<]+</title>", html):
                problems.append("no title")
            if not re.search(r'<meta name="description" content="[^"]+"', html):
                problems.append("no meta description")
        elif url in in_sitemap:
            problems.append("noindex/redirect page listed in sitemap")

        if indexable and re.search(r"/blog/[^/]+/$", url):
            ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            graph = json.loads(ld.group(1)).get("@graph", []) if ld else []
            post = next((g for g in graph if g.get("@type") == "BlogPosting"), None)
            if not post:
                problems.append("no BlogPosting JSON-LD")
            elif post["mainEntityOfPage"]["@id"] != canonical:
                problems.append("JSON-LD @id != canonical")

        status = "redirect" if is_redirect else ("OK" if not problems else "FAIL")
        rows.append((url, canonical or "-", "yes" if url in in_sitemap else "no",
                     "redirect" if is_redirect else (robots or "-"), status))
        errors += [f"{url}: {p}" for p in problems]

    if "--report" in argv:
        out = Path(argv[argv.index("--report") + 1])
        lines = ["| URL | Canonical URL | Sitemap | Robots | Status |", "|---|---|---|---|---|"]
        lines += [f"| {u} | {c} | {s} | {r} | {st} |" for u, c, s, r, st in rows]
        out.write_text("\n".join(lines) + "\n")

    ok = sum(r[4] == "OK" for r in rows)
    print(f"{len(rows)} pages: {ok} OK, {sum(r[4] == 'redirect' for r in rows)} redirect, "
          f"{len(errors)} problems; sitemap {len(entries)} URLs")
    for e in errors[:50]:
        print("FAIL", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
