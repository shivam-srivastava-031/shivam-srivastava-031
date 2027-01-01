"""Draw the activity panel for the profile README: latest commit per project, and code by language.

Usage: GITHUB_TOKEN=... python scripts/activity.py <output dir>
Only public repositories are read. Standard library only.
"""
import json
import os
import pathlib
import re
import sys
import urllib.request
from collections import Counter
from datetime import datetime
from html import escape

USER = "shivam-srivastava-031"
ROWS = 5
SKIP = re.compile(r"^(merge |initial commit$|update readme|changes$|updates?$)", re.I)
QUERY = """query($u:String!){user(login:$u){repositories(first:50,privacy:PUBLIC,isFork:false,
ownerAffiliations:OWNER,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{name
languages(first:20){edges{size node{name}}}
defaultBranchRef{target{... on Commit{history(first:15){nodes{abbreviatedOid committedDate messageHeadline}}}}}}}}}"""
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", ink="#e6edf3", mut="#9198a1", repo="#3fb950", sha="#d29922",
                 langs={"Python": "#3fb950", "TypeScript": "#4493f8", "JavaScript": "#bb8009", "Other": "#59636e"}),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d1d9e0", ink="#1f2328", mut="#59636e", repo="#1a7f37", sha="#9a6700",
                  langs={"Python": "#1a7f37", "TypeScript": "#0969da", "JavaScript": "#9a6700", "Other": "#a5aeb8"}),
}


def fetch():
    body = json.dumps({"query": QUERY, "variables": {"u": USER}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", body,
                                 {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-activity"})
    with urllib.request.urlopen(req, timeout=30) as res:
        data = json.load(res)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    return [r for r in data["data"]["user"]["repositories"]["nodes"] if r["name"] != USER]


def latest_commits(repos):
    rows = []
    for r in repos:
        history = ((r["defaultBranchRef"] or {}).get("target") or {}).get("history", {}).get("nodes", [])
        commit = next((c for c in history if not SKIP.match(c["messageHeadline"])), None)
        if commit:
            rows.append((commit["committedDate"], commit["abbreviatedOid"][:7], r["name"], commit["messageHeadline"]))
    return sorted(rows, reverse=True)[:ROWS]


def language_share(repos):
    size = Counter()
    for r in repos:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            size[name if name in THEMES["dark"]["langs"] else "Other"] += e["size"]
    total = sum(size.values()) or 1
    return [(n, size[n] / total) for n in THEMES["dark"]["langs"] if size[n]]


def clip(text, n):
    text = text.rstrip("…").strip()
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0].rstrip(" ,:;(") + "…"


def draw(t, commits, langs):
    w, top = 840, 104
    bar = top + len(commits) * 32 + 46
    h = bar + 62
    title = "Latest commits: " + "; ".join(f"{r}: {m}" for _, _, r, m in commits)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>',
           f'<style>text{{font-family:{SANS};fill:{t["ink"]};font-size:14px}}.m{{font-family:{MONO}}}.u{{fill:{t["mut"]}}}.h{{font-weight:600;font-size:16px}}'
           '@keyframes up{from{opacity:0;transform:translateX(-8px)}}.r{animation:up .45s ease-out both}'
           '@keyframes g{from{transform:scaleX(0)}}.g{transform-origin:32px 0;animation:g .9s cubic-bezier(.2,.8,.2,1) .5s both}'
           '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>',
           f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["line"]}"/>',
           f'<path d="M.5 40V10.5a10 10 0 0 1 10-10h{w-21}a10 10 0 0 1 10 10V40z" fill="{t["panel"]}" stroke="{t["line"]}"/>']
    out += [f'<circle cx="{22+i*20}" cy="20" r="6" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840"))]
    out.append(f'<text class="m u" x="{w/2}" y="25" text-anchor="middle" style="font-size:13px">shivam@lucknow: ~/projects</text>')
    out.append('<text class="h" x="32" y="74">Latest commits by project</text>')
    for i, (date, sha, repo, msg) in enumerate(commits):
        y = top + i * 32
        day = datetime.fromisoformat(date.replace("Z", "+00:00")).strftime("%d %b %Y").lstrip("0")
        out.append(f'<g class="r" style="animation-delay:{i*.12:.2f}s"><text class="m" x="32" y="{y}" style="fill:{t["sha"]}">{sha}</text>'
                   f'<text class="m" x="108" y="{y}" style="fill:{t["repo"]}">{escape(clip(repo, 26))}</text>'
                   f'<text x="336" y="{y}">{escape(clip(msg, 60))}</text><text class="u" x="808" y="{y}" text-anchor="end" style="font-size:13px">{day}</text></g>')
    out.append(f'<text class="h" x="32" y="{bar-12}">Code by language</text><g class="g">')
    x, full = 32.0, 776 - 2 * (len(langs) - 1)
    for name, share in langs:
        out.append(f'<rect x="{x:.1f}" y="{bar}" width="{full*share:.1f}" height="12" rx="3" fill="{t["langs"][name]}"/>')
        x += full * share + 2
    out.append("</g>")
    x = 32
    for name, share in langs:
        label = f"{name} {share*100:.0f}%"
        out.append(f'<circle cx="{x+5}" cy="{bar+33}" r="5" fill="{t["langs"][name]}"/><text x="{x+17}" y="{bar+38}">{label}</text>')
        x += 42 + len(label) * 8
    return "".join(out) + "</svg>\n"


if __name__ == "__main__":
    dest = pathlib.Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    repositories = fetch()
    commits, langs = latest_commits(repositories), language_share(repositories)
    if not commits:
        sys.exit("No commits found; keeping the old panel")
    for theme, tokens in THEMES.items():
        (dest / f"activity-{theme}.svg").write_text(draw(tokens, commits, langs), encoding="utf-8", newline="\n")
    print(*commits, *langs, sep="\n")
