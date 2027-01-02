# Prompt Oracle

A dark, retro-futuristic classical-mythology / early-computer field guide to agentic coding with Hermes Agent and Codex. The identity blends oracle imagery, Roman chapter marks, CRT scanlines, chromatic glitch, an animated signal ticker, a live status line, a header motion toggle, and a warm near-black/warm-gray/antique-gold palette.

An interactive, beginner-to-intermediate educational site about agentic coding with Hermes Agent and Codex. It teaches a practical loop — **Prompt → Plan → Patch → Prove** — with emphasis on clear requests, context, permissions, verification, and human review.

This is a student-made educational project. It is **not** official documentation for Hermes Agent, OpenAI, Codex, or Nous Research. Product details are general and change; check the official docs before relying on them.

## Pages

- `index.html` — landing page, core loop, course overview, tools summary, and next steps.
- `learn/index.html` — course overview and the six chapter links.
- `learn/01-what-is-agentic-coding.html` — autocomplete vs chat vs agents, and what “agentic” means.
- `learn/02-how-agents-work.html` — model, context, tools, runtime, loop, permissions, and failure modes.
- `learn/03-direct-the-agent.html` — request shape, context triage, plan-first vs act-first, and a prompt coach.
- `learn/04-check-the-work.html` — reading diffs, running checks, a diff-review exercise, and a review checklist.
- `learn/05-stay-safe.html` — least privilege, secrets, Git/reversibility, destructive actions, privacy, and permission scenarios.
- `learn/06-build-something-small.html` — capstone scoping, the full loop, documentation, and a local tracker.
- `lab.html` — practice exercises: prompt coach and context triage.
- `playbook.html` — copyable prompt templates and pre-flight, review, and safety checklists.
- `glossary.html` — searchable glossary.
- `tools.html` — a high-level Hermes Agent vs Codex comparison, with a “not a ranking” note.

## Run locally

Open `index.html` in a browser, or open the folder in VS Code and use the Live Server extension. There is no build step or framework required to view the site.

The site uses static HTML, CSS, and JavaScript. Relative paths work when the folder is opened directly or served from the repository root.

## Rebuild the generated pages

`build.py` is a small Python generator for the static pages. If you edit the content in `build.py`, run:

```bash
python build.py
```

It writes `index.html`, `learn/index.html`, `tools.html`, `lab.html`, `playbook.html`, `glossary.html`, and the six chapter pages. If you edit a generated HTML file directly, rerunning `build.py` will overwrite that change.

The page templates live near the top of `build.py`; the lesson content is defined as Python strings before the `pages` dictionary. The script writes only the generated HTML files and does not touch `assets/` or `preview.png`.

## Deploy to GitHub Pages

1. Push this folder to a GitHub repository.
2. In the repo, go to **Settings → Pages**.
3. Choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
4. Wait for the deployment to finish, then visit `https://<username>.github.io/<repo>/`.

For a project site, the repository name becomes the URL path. A custom domain can be configured later in the same Pages settings.

## What is interactive

- The header **motion toggle** turns off the ticker, glitch, scan sweeps, and hover motion; the choice is saved in this browser.
- The core **agent loop** on the home page, with Previous/Next and Play controls.
- Quick-check quizzes with feedback and reset on the chapter pages.
- A prompt coach in Chapter III and the Lab.
- A diff-review exercise in Chapter IV.
- Permission scenarios in Chapter V.
- A capstone tracker in Chapter VI that saves to `localStorage` in the browser.
- A searchable glossary.
- Copy buttons for prompt templates and code snippets.

The Lab is a practice simulation, not a live connection to Hermes Agent, Codex, or any model. It demonstrates the workflow and decision points; it does not call an AI or modify a real project.

## Notes and verification

- Responsive down to 320px; no page-level horizontal overflow at the tested widths.
- Interactive components were tested in a browser: loop navigation, quizzes, prompt coach, diff review, permission scenarios, tracker persistence, and glossary filtering.
- Copy buttons use the Clipboard API with a fallback. Automated clipboard access was blocked in the headless test environment, so the button reported “Copy failed” there; in a normal browser the click should copy the target text.
- The tracker stores progress only in the browser’s `localStorage`; nothing is uploaded.
- Product details were last checked against the official docs on Dec 29, 2026. Re-check them before publishing or relying on specific features.

## Structure

```text
.
├── index.html
├── learn/
│   ├── index.html
│   ├── 01-what-is-agentic-coding.html
│   ├── 02-how-agents-work.html
│   ├── 03-direct-the-agent.html
│   ├── 04-check-the-work.html
│   ├── 05-stay-safe.html
│   └── 06-build-something-small.html
├── lab.html
├── playbook.html
├── tools.html
├── glossary.html
├── assets/
│   ├── css/styles.css
│   ├── css/dark.css
│   └── js/main.js
├── build.py
└── preview.png
```

## License

No license has been chosen yet. Treat this as a personal educational project unless the author adds a license.