# UnMeta: instructions for any AI assistant or developer

Start here, whichever tool you are (Claude, ChatGPT/Codex, Gemini or a person). `CLAUDE.md` and `GEMINI.md` only point
to this file, so change the rules here.

## What this is

UnMeta (https://unmeta.vercel.app) is a free website that shows and removes hidden metadata from photos, videos, audio,
PDF and Office files. Everything runs in the visitor's browser; files are never uploaded. MIT licence. Website only:
the iPhone/Android app idea was dropped. "MetaClean" is the project's old name and is still the Python package name.

The owner's plans, to-do list, audit results and unpublished drafts are in a separate **private** repository,
`kabirsharma09/unmeta-notes`. Read its `README.md` before suggesting what to do next. If you can't open it, ask the owner.

## Working with the owner

- The owner is not a developer. Explain in plain words, decide technical details yourself, and check your own work.
- **Pushing to `main` puts the change live within minutes.** Push only when the owner says so ("push it live").
- Ask before anything public or hard to undo: posting, submitting forms, creating accounts, spending money, deleting.
- Never invent results, rankings or test outcomes. Say what was checked and what wasn't.

## Rules that must not be broken

1. **Files never leave the browser.** No upload, no third-party requests, no cookies. The only allowed connection is the
   cookieless Vercel Analytics page counter.
2. **Lossless.** Picture, frames, sound and document content stay byte-for-byte the same.
3. **Never report a file as clean if something private is left.** Say what can't be removed (for example SynthID).
4. **Security is a priority for the owner.** Keep the Content-Security-Policy, hash-pinned dependencies and SHA-pinned
   GitHub Actions. Go through `REVIEW.md` for every change.
5. **This repository is public.** No secrets, private notes, email addresses or employer names in files or commits.
   Commit with the owner's GitHub no-reply address (`git log -1 --format='%an <%ae>'` shows it):
   ```bash
   git config user.name "$(git log -1 --format=%an origin/main)"
   git config user.email "$(git log -1 --format=%ae origin/main)"
   ```
   Check that this prints a `users.noreply.github.com` address before committing.
6. **Copy must be true and consistent.** The site says "Free, with no limits and no account. Open source (MIT), made by
   Kabir Sharma. Not affiliated with unmeta.app or other tools called Unmeta." Other products share the name, so keep
   that line. The address stays `unmeta.vercel.app`; the owner has decided against buying a domain for now.

## Set up on a new computer

Needs Git, Python 3.13 or newer and Node 24 or newer.

```bash
git clone https://github.com/kabirsharma09/unmeta.git && cd unmeta
python3 -m venv .venv && .venv/bin/pip install -e ".[raw,dev]"
(cd engine && npm ci --ignore-scripts)
bash scripts/verify.sh                      # every automated check; must pass before you change anything
.venv/bin/unmeta serve                      # opens http://127.0.0.1:8765
```

No passwords, keys or `.env` files are needed.

## Where things are

| Path | What it is |
|---|---|
| `metaclean/static/index.html`, `app.js`, `app.css` | The home page and the tool |
| `metaclean/pages.py` | Text of the English landing pages and guides |
| `metaclean/site.py` | Builds pages, footer and structured data from the home page |
| `metaclean/i18n/` | Spanish, Brazilian Portuguese, German, French and Hindi |
| `metaclean/server.py` | Local server, static export, security headers, sitemap, `llms.txt` |
| `engine/src/` | The cleaning engine (TypeScript), built into `metaclean/static/engine.worker.js` |
| `tests/`, `engine/test/` | Automated tests |
| `.claude/skills/verify/SKILL.md` | How to check a change in a real browser. Plain text; useful to any tool |
| `REVIEW.md` | Review checklist |
| `docs/` | Original research and plan; launch post drafts |

## Making a change

| If you change | Also do |
|---|---|
| `engine/src/` | `cd engine && npm run build:web`, and commit the rebuilt worker |
| Text on any page | `.venv/bin/python scripts/lastmod.py` (updates that page's date in the sitemap) |
| Interface text in English | Add the new text to `metaclean/i18n/ui_keys.txt` and to all five languages, then `.venv/bin/python scripts/check_translation.py es` (and `pt-BR`, `de`, `fr`, `hi`) |
| Add a page | Add it in `pages.py`; run `design/og_cards.py` (share image), `scripts/write_vercel_json.py` (security headers) and `scripts/lastmod.py`, all with `.venv/bin/python` |
| Security headers | `.venv/bin/python scripts/write_vercel_json.py` |

Then, every time:

1. `bash scripts/verify.sh` must pass.
2. For anything visible, run the site and look at it on desktop and phone widths, and clean a real file.
3. Show the owner, and wait for their go-ahead.
4. Push to `main`. Vercel deploys it, and a GitHub Action then tells Bing and other IndexNow search engines.
5. Check that the GitHub checks are green and that the change shows on https://unmeta.vercel.app.

If the Vercel check says "Deployment rate limited", nothing is wrong with the code: the owner's Vercel account, shared
with other projects, has used up its daily deployments. The live site stays as it was. Redeploy the latest commit from the
Vercel dashboard, or push again, a day later.

To undo a bad release: `git revert <commit>` and push, or promote the previous deployment in the Vercel dashboard.

Dependabot opens pull requests for library updates. Merge one only when its checks pass and `scripts/verify.sh` passes
with it; merging also deploys.

## When you finish

Update this file if a rule or step changed, and the to-do list in `unmeta-notes` if a task was done or added. The next
session may be a different AI tool that knows only what is written down.
