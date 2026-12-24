#!/usr/bin/env python3
"""Rebuild the homepage guest reviews from data/reviews.json (newest first in the file).
Only real guest words, as written. Do not hand-edit between the REVIEWS markers."""
import html, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
reviews = json.loads((root / "data/reviews.json").read_text(encoding="utf-8"))["reviews"]
e = html.escape


def card(r):
    stars = ""
    if r.get("stars"):
        stars = (f'<span class="review-stars" role="img" aria-label="{r["stars"]} out of 5 stars">'
                 + "★" * r["stars"] + "</span>")
    link = ""
    if r.get("episode"):
        link = (f'\n        <a class="review-link" href="{e(r["episode"])}" target="_blank" rel="noopener">'
                '<i class="fa-solid fa-play"></i> Watch the episode</a>')
    return f'''      <figure class="review-card">
        <figcaption>
          <img src="{e(r["photo"])}" alt="{e(r["name"])}" width="64" height="64" loading="lazy">
          <div>
            <h3>{e(r["name"])}</h3>
            <p class="review-role">{e(r["role"])}</p>
            <p class="review-meta">{stars}<span>{e(r["date"])}</span></p>
          </div>
        </figcaption>
        <blockquote>{e(r["text"])}</blockquote>{link}
      </figure>'''


page = root / "index.html"
src = page.read_text(encoding="utf-8")
block = "<!-- REVIEWS:START -->\n" + "\n".join(map(card, reviews)) + "\n      <!-- REVIEWS:END -->"
out, n = re.subn(r"<!-- REVIEWS:START -->.*?<!-- REVIEWS:END -->", lambda _: block, src, flags=re.S)
if n != 1:
    raise SystemExit("REVIEWS markers not found in index.html")
page.write_text(out, encoding="utf-8")
print(f"{len(reviews)} review(s) written")
