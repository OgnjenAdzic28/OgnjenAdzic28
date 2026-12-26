"""Keep the profile in sync with the three posts on my homepage."""

import json
import re
import sys
from pathlib import Path

site = "https://ognjenadzic.com"
posts = json.load(sys.stdin)["recent"]

# An incomplete feed during an outage should leave the last good list intact.
if len(posts) != 3 or len({post["slug"] for post in posts}) != 3:
    raise ValueError("Expected three distinct posts")

links = []
for post in posts:
    title = " ".join(post["title"].split())
    slug = post["slug"]
    if not title or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Invalid article title or slug")
    label = re.sub(r"([\\\[\]<>*_&~`])", r"\\\1", title)
    links.append(f"- [{label}]({site}/writing/{slug})")

readme = Path("README.md")
start = "<!-- writing:start -->"
end = "<!-- writing:end -->"
before, rest = readme.read_text().split(start)
_, after = rest.split(end)
readme.write_text("\n".join([before + start, *links, end + after]))
