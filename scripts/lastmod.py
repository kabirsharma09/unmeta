"""Keep metaclean/lastmod.json in step with the pages: each page's date changes only when its own content changes.

    python scripts/lastmod.py          # update dates of pages whose content changed (to today)
    python scripts/lastmod.py --check  # exit 1 if a page changed without its date being updated
"""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from metaclean import i18n  # noqa: E402
from metaclean.pages import PAGES  # noqa: E402
from metaclean.site import LASTMOD_FILE  # noqa: E402


def digest(obj) -> str:
    raw = obj if isinstance(obj, bytes) else json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()[:16]


def current() -> dict[str, str]:
    pages = {"/": digest((ROOT / "metaclean/static/index.html").read_bytes())}
    pages |= {f"/{p['slug']}/": digest(p) for p in PAGES}
    pages |= {f"/{slug}/": digest(p) for slug, (_, p) in i18n.TRANSLATED.items()}
    return pages


def main() -> int:
    stored = json.loads(LASTMOD_FILE.read_text()) if LASTMOD_FILE.exists() else {}
    now = current()
    stale = [k for k, h in now.items() if stored.get(k, {}).get("hash") != h] + [k for k in stored if k not in now]
    if "--check" in sys.argv:
        if stale:
            print("lastmod.json is out of date for:", ", ".join(stale[:8]), "... run: python scripts/lastmod.py")
            return 1
        print(f"ok ({len(now)} pages)")
        return 0
    today = date.today().isoformat()
    out = {k: (stored[k] if k not in stale else {"date": today, "hash": h}) for k, h in now.items()}
    LASTMOD_FILE.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(f"updated {len(stale)} of {len(now)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
