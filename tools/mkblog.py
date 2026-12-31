#!/usr/bin/env python3
"""Build the blog: blog/index.html and one page per post.

    python3 tools/mkblog.py

Posts are listed below, newest first. Each post's body is HTML in tools/posts/<slug>.html; its
image is a portrait (4:5 crop of a 9:16 picture) in assets/blog/. The page around it (head, nav,
menu, footer, scripts) comes from tools/blog-shell.html, with {{TITLE}}, {{DESC}}, {{OGIMAGE}} and
{{MAIN}} filled in, so the blog always matches the rest of the site.
"""

import html
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://kalyppso.github.io/website"

POSTS = [
    {
        "slug": "agents-finish",
        "tag": "Engineering",
        "date": "2026-12-31",
        "title": "How KALYPSO keeps agents from getting stuck",
        "lead": "The harness decides when a task is done. Agents show evidence, a stuck detector asks for new ideas, and every retry starts fresh with a note on what failed.",
        "image": "spiral-smoke",
        "alt": "A glass spiral shell in smoky light",
    },
    {
        "slug": "forks-playbooks-servers",
        "tag": "Product",
        "date": "2026-12-30",
        "title": "Forks, playbooks, skills and servers",
        "lead": "Fork an agent from any message, run playbooks with roles from agent files, install skills from git, import servers from Ansible, and spend less per task.",
        "image": "valve-rose",
        "alt": "A closed glass shell in rose haze",
    },
    {
        "slug": "memory",
        "tag": "Product",
        "date": "2026-12-02",
        "title": "How KALYPSO remembers",
        "lead": "Pasting every note into every prompt doesn't scale. In KALYPSO 1.0, agents start with a small index of what they know and look up the rest when they need it.",
        "image": "layers-blue",
        "alt": "Layered glass shells in blue light",
    },
    {
        "slug": "first-crew",
        "tag": "Guide",
        "date": "2026-12-01",
        "title": "Your first crew in ten minutes",
        "lead": "From installing KALYPSO to a crew doing real work: connect a model, ask kalypso, follow the Board, and set your limits once.",
        "image": "shells-coral",
        "alt": "Five translucent shells in coral light",
    },
    {
        "slug": "kx-undo",
        "tag": "Product",
        "date": "2026-11-30",
        "title": "Let kalypso set things up, and undo anything",
        "lead": "Ask for a sandbox, a budget and a rule in one message. kalypso asks before giving agents more reach, never sees a secret, and every change has an Undo.",
        "image": "penshell-smoke",
        "alt": "A translucent glass shell in smoky twilight",
    },
    {
        "slug": "task-checks",
        "tag": "Product",
        "date": "2026-11-29",
        "title": "Done means the check passes",
        "lead": "Agents judge their own work kindly. In KALYPSO 1.0 a task is done when its check command passes, and a failure goes back to the agent with the real error.",
        "image": "penshell-twilight",
        "alt": "A translucent glass shell in twilight",
    },
    {
        "slug": "spending-less",
        "tag": "Engineering",
        "date": "2026-11-28",
        "title": "Spending less without making agents worse",
        "lead": "Most of what a coding agent reads is tool output. Here is how KALYPSO trims it, stops agents going in circles, and keeps long runs within any model's limit.",
        "image": "layers-fans",
        "alt": "Layered translucent glass fans",
    },
    {
        "slug": "keys-stay-home",
        "tag": "Security",
        "date": "2026-11-15",
        "title": "Your agents shouldn't hold your keys",
        "lead": "An agent that can read a key can leak it. So in KALYPSO, agents never get one. Here is how the keys stay home, and what changed this week.",
        "image": "valve-teal",
        "alt": "A closed glass shell in teal haze",
    },
    {
        "slug": "any-provider-egress-board",
        "tag": "Product",
        "date": "2026-11-14",
        "title": "Any AI provider, an egress proxy and Board tasks",
        "lead": "Three larger pieces landed on main: bring any model, keep each sandbox's traffic on a leash, and hand work out as tasks. They ship in the next release.",
        "image": "fans-coral",
        "alt": "Five translucent glass fans on a coral and blue gradient",
    },
    {
        "slug": "meet-kalypso",
        "tag": "Release",
        "date": "2026-11-13",
        "title": "Meet kalypso: one chat that runs your crew",
        "lead": "KALYPSO 0.2.2 beta adds kalypso, an agent you talk to that plans the work and hands it to the rest of your crew.",
        "image": "spiral-amber",
        "alt": "A glass spiral shell with amber edges",
    },
]

e = html.escape


def when(p):
    d = date.fromisoformat(p["date"])
    return f'<time datetime="{p["date"]}">{d.strftime("%B")} {d.day}, {d.year}</time>'


def cover(p, cls=""):
    return (
        f'<div class="post-cover {cls}"><img src="../assets/blog/{p["image"]}.webp" alt="{e(p["alt"])}" '
        f'width="720" height="1280" loading="lazy" decoding="async"></div>'
    )


def page(title, desc, og, main):
    shell = open(os.path.join(ROOT, "tools", "blog-shell.html")).read()
    return (
        shell.replace("{{TITLE}}", e(title))
        .replace("{{DESC}}", e(desc))
        .replace("{{OGIMAGE}}", og)
        .replace("{{MAIN}}", main)
    )


def index():
    # One featured post with a wide crop of its art, then a calm list: date and tag, title, lead,
    # and a small square of the art on the right.
    f = POSTS[0]
    featured = (
        f'    <a class="blog-feature" href="{f["slug"]}.html">\n'
        f"      {cover(f, 'feature-art')}\n"
        f'      <div class="blog-feature-copy"><p class="post-meta"><span class="tag">Latest · {f["tag"]}</span>{when(f)}</p>'
        f'<h2>{e(f["title"])}</h2><p>{e(f["lead"])}</p><span class="blog-read">Read the post →</span></div>\n'
        f"    </a>"
    )
    rows = []
    for p in POSTS[1:]:
        rows.append(
            f'      <li><a class="blog-row" href="{p["slug"]}.html">\n'
            f'        <p class="post-meta"><span class="tag">{p["tag"]}</span>{when(p)}</p>\n'
            f'        <div class="blog-row-copy"><h2>{e(p["title"])}</h2><p>{e(p["lead"])}</p></div>\n'
            f"        {cover(p, 'row-art')}\n"
            f"      </a></li>"
        )
    main = (
        '    <section class="blog-head">\n'
        '      <span class="tag">Blog</span>\n'
        "      <h1>Notes from the workshop.</h1>\n"
        "      <p class=\"sub\">What we're building into KALYPSO, why, and how it works underneath.</p>\n"
        "    </section>\n"
        '    <section class="blog-index">\n' + featured + '\n    <ul class="blog-rows">\n' + "\n".join(rows) + "\n    </ul>\n    </section>"
    )
    first = POSTS[0]
    return page(
        "Blog · KALYPSO",
        "What we're building into KALYPSO, why, and how it works underneath.",
        f"{SITE}/assets/blog/{first['image']}.webp",
        main,
    )


def post(i, p):
    body = open(os.path.join(ROOT, "tools", "posts", f"{p['slug']}.html")).read().strip()
    others = [POSTS[(i + k) % len(POSTS)] for k in (1, 2)]
    more = "".join(
        f'<a class="post-next" href="{o["slug"]}.html"><span>{o["tag"]} · {when(o)}</span><b>{e(o["title"])}</b></a>' for o in others
    )
    main = (
        '    <article class="post">\n'
        '      <header class="post-head with-art">\n'
        '        <div class="post-head-copy">\n'
        '          <a class="post-back" href="./">&larr; All posts</a>\n'
        f'          <p class="post-meta"><span class="tag">{p["tag"]}</span>{when(p)}</p>\n'
        f'          <h1>{e(p["title"])}</h1>\n'
        f'          <p class="post-lead">{e(p["lead"])}</p>\n'
        "        </div>\n"
        f"        {cover(p, 'post-art')}\n"
        "      </header>\n"
        f'      <div class="post-body">\n{body}\n</div>\n'
        f'      <footer class="post-more"><p>Keep reading</p>{more}</footer>\n'
        "    </article>"
    )
    return page(f"{p['title']} · KALYPSO", p["lead"], f"{SITE}/assets/blog/{p['image']}.webp", main)


def main():
    out = os.path.join(ROOT, "blog")
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(index())
    for i, p in enumerate(POSTS):
        with open(os.path.join(out, f"{p['slug']}.html"), "w") as f:
            f.write(post(i, p))
    print(f"wrote blog/index.html and {len(POSTS)} posts")


if __name__ == "__main__":
    main()
