"""Draw assets/analytics.svg: GitHub activity, stats and languages in Mac-style windows.

Runs in GitHub Actions (stdlib only). Needs GITHUB_TOKEN and GH_USER in the environment.
Run with --sample to render made-up numbers locally without calling the API.
"""
import json
import os
import sys
import urllib.request
from datetime import date, timedelta
from html import escape

USER = os.environ.get("GH_USER", "keerthi-180205")
OUT = os.environ.get("OUT", "assets/analytics.svg")
HIDE_LANGS = {"Jupyter Notebook", "HTML", "CSS"}   # add or remove names here
DAYS = 31

# Colours match assets/terminal-profile.svg
BG, PANEL, INNER, LINE = "#0d1117", "#131a22", "#0d1117", "#30363d"
TEXT, MUTED, LABEL = "#f0f6fc", "#a7b5c2", "#bdc9d4"
BLUE, GREEN, ORANGE, PURPLE, CYAN = "#a5d6ff", "#7ee787", "#ffba76", "#d2a8ff", "#58c7e8"
FONT = "DejaVu Sans Mono, monospace"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100) {
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
                 "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GitHub API error: {data['errors']}")
    u = data["data"]["user"]
    cc = u["contributionsCollection"]
    days = [(d["date"], d["contributionCount"])
            for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    langs, stars = {}, 0
    for repo in u["repositories"]["nodes"]:
        stars += repo["stargazerCount"]
        for e in repo["languages"]["edges"]:
            n = e["node"]
            langs.setdefault(n["name"], [0, n["color"] or "#8b949e"])[0] += e["size"]
    return {
        "days": days,
        "year_total": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "stars": stars,
        "langs": langs,
    }


def sample():
    start = date(2026, 1, 1)
    counts = [0, 0, 3, 0, 6, 19, 0, 0, 6, 0, 0, 0, 0, 2, 0, 19, 5, 15, 13, 12, 18, 9, 16, 1, 4, 3, 2, 0, 1, 2, 3]
    days = [((start + timedelta(i)).isoformat(), 0 if i < 300 else 1) for i in range(330)]
    days += [((start + timedelta(330 + i)).isoformat(), c) for i, c in enumerate(counts)]
    return {"days": days, "year_total": 321, "commits": 273, "prs": 3, "issues": 6, "stars": 3,
            "langs": {"Python": [5920, "#3572A5"], "JavaScript": [2428, "#f1e05a"],
                      "TypeScript": [1391, "#3178c6"], "CSS": [225, "#563d7c"],
                      "Java": [27, "#b07219"], "Dockerfile": [9, "#384d54"]}}


def streaks(days):
    counts = [c for _, c in sorted(days)]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:      # today not counted yet: start from yesterday
        i -= 1
    while i >= 0 and counts[i]:
        current += 1
        i -= 1
    return current, longest


def window(x, y, w, h, title):
    return (f'<rect x="{x + .5}" y="{y + .5}" width="{w}" height="{h}" rx="8" fill="{PANEL}" stroke="{LINE}"/>'
            f'<path d="M{x + 1} {y + 35}H{x + w}" stroke="{LINE}"/>'
            f'<circle cx="{x + 18}" cy="{y + 18}" r="4" fill="#ff7b72"/>'
            f'<circle cx="{x + 33}" cy="{y + 18}" r="4" fill="#e3b341"/>'
            f'<circle cx="{x + 48}" cy="{y + 18}" r="4" fill="#56d364"/>'
            f'<text x="{x + 72}" y="{y + 23}" fill="{MUTED}" font-size="13">{escape(title)}</text>')


def activity(d, x, y, w, h):
    recent = sorted(d["days"])[-DAYS:]
    counts = [c for _, c in recent]
    total = sum(counts)
    top = max(counts + [1])
    out = [window(x, y, w, h, f"contributions --last {DAYS}d")]
    out.append(f'<text x="{x + w - 16}" y="{y + 23}" fill="{GREEN}" font-size="13" text-anchor="end">'
               f'{total} contributions</text>')
    cx, cy, cw, ch = x + 44, y + 58, w - 64, h - 100
    for k in range(5):
        gy = cy + ch - ch * k / 4
        out.append(f'<path d="M{cx} {gy:.1f}H{cx + cw}" stroke="#21262d"/>')
        out.append(f'<text x="{cx - 8}" y="{gy + 4:.1f}" fill="{MUTED}" font-size="10" text-anchor="end">'
                   f'{round(top * k / 4)}</text>')
    step = cw / max(len(counts) - 1, 1)
    pts = [(cx + i * step, cy + ch - ch * c / top) for i, c in enumerate(counts)]
    line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    out.append(f'<polygon points="{cx},{cy + ch} {line} {cx + cw},{cy + ch}" fill="url(#area)"/>')
    out.append(f'<polyline points="{line}" fill="none" stroke="{CYAN}" stroke-width="2.5" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    for (px, py), c in zip(pts, counts):
        if c:
            out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{BLUE}"/>')
    for i, (ds, _) in enumerate(recent):
        if i % 5 == 0 or i == len(recent) - 1:
            dd = date.fromisoformat(ds)
            anchor = "end" if i == len(recent) - 1 else "middle"
            out.append(f'<text x="{cx + i * step:.1f}" y="{cy + ch + 20}" fill="{MUTED}" font-size="10" '
                       f'text-anchor="{anchor}">{dd.day} {dd.strftime("%b")}</text>')
    return "".join(out)


def stats(d, x, y, w, h):
    cur, longest = streaks(d["days"])
    tiles = [("CONTRIBUTIONS", d["year_total"], "last 12 months", BLUE),
             ("COMMITS", d["commits"], "last 12 months", GREEN),
             ("CURRENT STREAK", f"{cur}d", f"longest {longest}d in 12 months", ORANGE),
             ("PRS · ISSUES · STARS", f'{d["prs"]} · {d["issues"]} · {d["stars"]}', "last 12 months", PURPLE)]
    out = [window(x, y, w, h, "github-stats.json")]
    tw, th, gap = (w - 42) / 2, (h - 73) / 2, 10
    for i, (lab, val, sub, col) in enumerate(tiles):
        tx = x + 16 + (i % 2) * (tw + gap)
        ty = y + 50 + (i // 2) * (th + gap)
        out.append(f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="6" '
                   f'fill="{INNER}" stroke="#26323e"/>')
        out.append(f'<text x="{tx + 14:.1f}" y="{ty + 24:.1f}" fill="{LABEL}" font-size="12">{lab}</text>')
        out.append(f'<text x="{tx + 14:.1f}" y="{ty + 56:.1f}" fill="{col}" font-size="26" '
                   f'font-weight="bold">{val}</text>')
        out.append(f'<text x="{tx + 14:.1f}" y="{ty + 76:.1f}" fill="{MUTED}" font-size="11">{sub}</text>')
    return "".join(out)


def languages(d, x, y, w, h):
    items = [(n, s, c) for n, (s, c) in d["langs"].items() if n not in HIDE_LANGS]
    items.sort(key=lambda t: -t[1])
    items = items[:6]
    total = sum(s for _, s, _ in items) or 1
    out = [window(x, y, w, h, "languages --by-bytes")]
    bx, bw = x + 16, w - 32
    off = 0
    for n, s, c in items:
        seg = bw * s / total
        out.append(f'<rect x="{bx + off:.1f}" y="{y + 52}" width="{max(seg, 1):.1f}" height="10" fill="{c}"/>')
        off += seg
    out.append(f'<rect x="{bx}" y="{y + 52}" width="{bw}" height="10" rx="5" fill="none" stroke="{PANEL}" '
               f'stroke-width="3"/>')
    row_h = (h - 92) / 6
    for i, (n, s, c) in enumerate(items):
        ry = y + 92 + i * row_h
        pct = 100 * s / total
        out.append(f'<circle cx="{bx + 6}" cy="{ry - 4:.1f}" r="5" fill="{c}"/>')
        out.append(f'<text x="{bx + 20}" y="{ry:.1f}" fill="{TEXT}" font-size="13">{escape(n)}</text>')
        out.append(f'<text x="{x + w - 16}" y="{ry:.1f}" fill="{MUTED}" font-size="13" '
                   f'text-anchor="end">{pct:.1f}%</text>')
    return "".join(out)


def render(d):
    W, H = 960, 560
    body = [
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="2"/>',
        activity(d, 14, 14, W - 29, 250),
        stats(d, 14, 278, 540, 267),
        languages(d, 568, 278, W - 583, 267),
    ]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-labelledby="t"><title id="t">GitHub activity, stats and languages for {USER}</title>'
            f'<defs><linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{CYAN}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient></defs>'
            f'<g font-family="{FONT}">{"".join(body)}</g></svg>')


BADGES = {  # saved into assets/badges/ so the README never depends on GitHub's image proxy
    "portfolio": "Portfolio-1F3A5F?style=for-the-badge&logo=googlechrome&logoColor=white",
    "resume": "Resume-1F3A5F?style=for-the-badge&logo=readthedocs&logoColor=white",
    "linkedin": "LinkedIn-1F3A5F?style=for-the-badge&logo=linkedin&logoColor=white",
    "email": "Email-1F3A5F?style=for-the-badge&logo=gmail&logoColor=white",
    "youtube": "YouTube-1F3A5F?style=for-the-badge&logo=youtube&logoColor=white",
    "leetcode": "LeetCode-1F3A5F?style=for-the-badge&logo=leetcode&logoColor=white",
    "discord": "Discord-1F3A5F?style=for-the-badge&logo=discord&logoColor=white",
    "instagram": "Instagram-1F3A5F?style=for-the-badge&logo=instagram&logoColor=white",
}


def save_badges(folder="assets/badges"):
    os.makedirs(folder, exist_ok=True)
    for name, spec in BADGES.items():
        req = urllib.request.Request("https://img.shields.io/badge/" + spec,
                                     headers={"User-Agent": "profile-readme"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                svg = r.read()
        except OSError as e:
            print(f"badge {name} skipped: {e}")
            continue
        with open(f"{folder}/{name}.svg", "wb") as f:
            f.write(svg)


if __name__ == "__main__":
    if "--sample" not in sys.argv:
        save_badges()
    data = sample() if "--sample" in sys.argv else fetch()
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w") as f:
        f.write(render(data))
    print(f"wrote {OUT}")
