"""Allow per-page social image overrides via page frontmatter."""

from __future__ import annotations

from typing import Any


def on_page_markdown(markdown: str, page: Any, config: Any, files: Any) -> str:
    meta = getattr(page, "meta", None) or {}
    image = meta.get("image")
    if image:
        page.meta["social_image"] = image
    return markdown
