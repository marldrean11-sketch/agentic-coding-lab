from pathlib import Path

ROOT = Path(__file__).resolve().parent


def nav_links(base, active):
    links = [
        ("Learn", "learn/index.html", "learn"),
        ("Lab", "lab.html", "lab"),
        ("Tools", "tools.html", "tools"),
        ("Playbook", "playbook.html", "playbook"),
        ("Glossary", "glossary.html", "glossary"),
    ]
    return "\n".join(
        f'        <a href="{base}{href}"{" aria-current=\"page\"" if active == key else ""}>{label}</a>'
        for label, href, key in links
    )


def page(title, description, content, active="", base="./"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="color-scheme" content="dark">
    <meta name="theme-color" content="#070a09">
    <meta name="description" content="{description}">
    <title>{title}</title>
    <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23070a09'/%3E%3Ccircle cx='32' cy='32' r='17' fill='none' stroke='%23e9e4d6' stroke-width='3'/%3E%3Ccircle cx='32' cy='32' r='4' fill='%23c9a46a'/%3E%3Cpath d='M32 8v10M32 46v10M8 32h10M46 32h10' stroke='%237fd6c4' stroke-width='2'/%3E%3Cpath d='M44 18l10-8M44 46l10 8' stroke='%23d77fa8' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700;800&family=Oswald:wght@200;300;400&family=Public+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=VT323&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{base}assets/css/styles.css">
    <link rel="stylesheet" href="{base}assets/css/dark.css">
</head>
<body class="{active}">
  <a class="skip-link" href="#main">Skip to content</a>

  <div class="statusbar" aria-hidden="true">
      <div class="wrap status-inner">
        <span>Prompt Oracle</span>
        <span class="status-sep">/</span>
        <span>Course 01</span>
        <span class="status-sep">/</span>
        <span>Human in the loop</span>
        <span class="status-spacer"></span>
        <span class="status-live"><i></i> <span id="status-text">System online</span></span>
      </div>
    </div>

    <header class="site-header">
      <div class="wrap header-inner">
        <a class="brand" href="{base}index.html">
          <span class="brand-mark" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="7.25" stroke="currentColor" stroke-width="1.8"/>
              <circle cx="12" cy="12" r="2.4" fill="currentColor"/>
              <path d="M12 2.5v3.2M12 18.3v3.2M2.5 12H5.7M18.3 12H21.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              <path d="M18.5 4.5l2.4-2.4M18.5 19.5l2.4 2.4M5.5 4.5L3.1 2.1M5.5 19.5l-2.4 2.4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" opacity=".7"/>
            </svg>
          </span>
          <span class="brand-text">
            <strong class="glitch" data-text="Prompt Oracle">Prompt Oracle</strong>
            <small>Agentic coding course</small>
          </span>
        </a>
      <nav class="site-nav" aria-label="Primary">
      {nav_links(base, active)}
            </nav>
            <button class="motion-toggle" id="motion-toggle" type="button" aria-pressed="true" aria-label="Motion on" hidden>
              <span class="motion-icon" aria-hidden="true"></span>
              <span class="motion-label">Motion on</span>
            </button>
            <a class="header-cta" href="{base}learn/index.html">Start learning</a>
      <details class="mobile-nav">
        <summary>Menu</summary>
        <nav aria-label="Mobile">
          <a href="{base}learn/index.html">Course</a>
          <a href="{base}lab.html">Lab</a>
          <a href="{base}tools.html">Tools</a>
          <a href="{base}playbook.html">Playbook</a>
          <a href="{base}glossary.html">Glossary</a>
          <a class="mobile-cta" href="{base}learn/index.html">Start learning</a>
        </nav>
      </details>
    </div>
  </header>

  <main id="main">
{content}
  </main>

    <div class="ticker" aria-hidden="true">
      <div class="ticker-track">
        <span>Prompt → Plan → Patch → Prove</span><span class="ticker-sep">✦</span>
        <span>Human in the loop</span><span class="ticker-sep">✦</span>
        <span>Context first</span><span class="ticker-sep">✦</span>
        <span>No secrets in prompts</span><span class="ticker-sep">✦</span>
        <span>Verify, don’t trust</span><span class="ticker-sep">✦</span>
        <span>Prompt → Plan → Patch → Prove</span><span class="ticker-sep">✦</span>
        <span>Human in the loop</span><span class="ticker-sep">✦</span>
        <span>Context first</span><span class="ticker-sep">✦</span>
        <span>No secrets in prompts</span><span class="ticker-sep">✦</span>
        <span>Verify, don’t trust</span><span class="ticker-sep">✦</span>
      </div>
    </div>

    <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
              <strong class="glitch" data-text="Prompt Oracle">Prompt Oracle</strong>
              <p>A retro-futuristic, mythic field guide to agentic coding with Hermes Agent and Codex.</p>
              <p><span class="footer-terminal">&gt;</span> ready when you are.</p>
            </div>
      <nav aria-label="Footer">
        <a href="{base}index.html">Home</a>
        <a href="{base}learn/index.html">Learn</a>
        <a href="{base}lab.html">Lab</a>
        <a href="{base}tools.html">Tools</a>
        <a href="{base}playbook.html">Playbook</a>
        <a href="{base}glossary.html">Glossary</a>
      </nav>
      <div>
        <p>Last verified: Dec 29, 2026.</p>
        <p>Product details are general and change. Check official docs before relying on them.</p>
      </div>
    </div>
    <div class="wrap footer-bottom">
      <p>Student-made educational project. Not official documentation for Hermes Agent or Codex. Not affiliated with Nous Research or OpenAI.</p>
    </div>
  </footer>

  <script src="{base}assets/js/main.js"></script>
</body>
</html>
"""


def module_row(num, myth, title, description, tag, href):
    return f"""        <a class="module-row" href="{href}">
          <span class="module-num">{num}</span>
          <div>
            <p class="module-myth">{title}</p>
            <h2 class="module-title">{myth}</h2>
            <p>{description}</p>
          </div>
          <span class="module-tag">{tag}</span>
        </a>"""


def module_row_home(num, myth, title, description, tag, href):
    return f"""        <a class="module-row module-row-home" href="{href}">
          <span class="module-num">{num}</span>
          <div class="module-main">
            <p class="module-myth">{title}</p>
            <h2 class="module-title">{myth}</h2>
            <p class="module-desc">{description}</p>
          </div>
          <span class="module-side">
            <span class="module-tag">{tag}</span>
            <span class="module-arrow" aria-hidden="true">→</span>
          </span>
        </a>"""


CHAPTERS = {
    "01": ("I", "The Automaton"),
    "02": ("II", "The Nervous System"),
    "03": ("III", "The Directive"),
    "04": ("IV", "The Proof"),
    "05": ("V", "The Ward"),
    "06": ("VI", "The Forge"),
}


def chapter_label(label):
    if not label or not label.startswith("Module "):
        return label or ""
    number, _, title = label.partition(": ")
    roman = CHAPTERS.get(number.replace("Module ", ""), ("", ""))[0]
    return f"Chapter {roman}: {title}"


def lesson_page(number, title, summary, meta, content, toc, next_href, next_title, prev_href=None, prev_title=None):
    chapter_num, chapter_name = CHAPTERS.get(number, ("", ""))
    next_title = chapter_label(next_title)
    if prev_title:
        prev_title = chapter_label(prev_title)
    prev = ""
    if prev_href:
        prev = f'<a href="{prev_href}">← {prev_title}</a>'
    else:
        prev = '<span class="fine">Start of the course</span>'

    return f"""<div class="wrap">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="../index.html">Home</a> <span aria-hidden="true">/</span>
        <a href="../learn/index.html">Learn</a> <span aria-hidden="true">/</span>
        Chapter {chapter_num} · {chapter_name}
      </nav>

      <header class="lesson-header">
        <div class="chapter-mark" aria-hidden="true">{chapter_num}</div>
        <p class="eyebrow"><span class="chapter-index">{chapter_num}</span> Chapter · {chapter_name} <span class="eyebrow-sep">/</span> Learn</p>
        <h1>{title}</h1>
        <p class="lede">{summary}</p>
        <div class="lesson-meta"><span>Chapter {chapter_num}</span>{meta}</div>
      </header>

      <div class="lesson-layout">
        <div class="lesson-content">
          {content}
        </div>
        <aside class="lesson-aside" aria-label="Chapter navigation">
          <h2>Chapter contents</h2>
          <ul>
|{toc}
          </ul>
          <div class="note">
            <span class="note-label">Oracle note</span>
            <p>The agent is a tool, not an authority. You stay responsible for what ships.</p>
          </div>
          <p class="fine"><a href="../learn/index.html">All chapters</a></p>
        </aside>
      </div>

      <div class="pagination">
        {prev}
        <a href="{next_href}">{next_title} →</a>
      </div>
    </div>"""


# Home
home = f"""<section class="hero home-hero" id="top">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="eyebrow-index">01 / Course</span> A mythic field guide · Beginner to intermediate</p>
      <h1 class="hero-title">Learn to code with an <span class="glitch" data-text="agent">agent</span>—without outsourcing your brain.</h1>
      <p class="lede">A hands-on course in working with AI coding agents. Learn the loop, write clearer requests, and verify the result—using Hermes Agent and Codex as examples.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="learn/01-what-is-agentic-coding.html">Start Chapter I</a>
        <a class="btn btn-ghost" href="#loop">Enter the loop</a>
      </div>
      <p class="hero-outcome"><span>By the end</span> Scope a small task, write a clear request, review the diff, and check that it works.</p>
      <p class="fine">A student-made educational project · Not official documentation for Hermes Agent or Codex.</p>
    </div>

    <div class="hero-visual">
      <div class="loop-card">
        <div class="loop-card-head">
          <span>Oracle loop / 01</span>
          <span class="status-pill">Human in the loop</span>
        </div>
        <ol class="loop-bars">
          <li class="is-active">
            <span class="loop-num">01</span>
            <span class="loop-bar-copy"><strong>Prompt</strong><small>Goal, context, constraints</small></span>
          </li>
          <li>
            <span class="loop-num">02</span>
            <span class="loop-bar-copy"><strong>Plan</strong><small>Scope, permissions, risk</small></span>
          </li>
          <li>
            <span class="loop-num">03</span>
            <span class="loop-bar-copy"><strong>Patch</strong><small>Edits and tool use</small></span>
          </li>
          <li>
            <span class="loop-num">04</span>
            <span class="loop-bar-copy"><strong>Prove</strong><small>Tests, diff, reproduction</small></span>
          </li>
        </ol>
        <div class="loop-return" aria-hidden="true">
          <span>Prove</span>
          <svg viewBox="0 0 48 14" fill="none">
            <path d="M2 7h42M34 1l6 6-6 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>Prompt</span>
        </div>
        <p class="loop-note">The agent acts. You check. The loop repeats when the work isn’t done.</p>
      </div>
      <p class="visual-caption">One small task, four moves, one human decision at a time.</p>
    </div>
  </div>
  <div class="hero-foot">
    <div class="wrap hero-foot-inner">
      <span>Course 01</span>
      <span class="hero-foot-path">Prompt → Plan → Patch → Prove</span>
      <span>Human in the loop</span>
      <span class="hero-foot-note">Six chapters · one habit</span>
    </div>
  </div>
</section>

<section class="section home-premise">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The premise / 02</p>
      <h2>A practical course in working with AI coding agents.</h2>
      <p class="section-lede">This is not a list of tricks. It is a workflow for getting useful help from an agent while keeping your judgment, your code, and your accountability intact.</p>
    </div>
    <div class="premise-grid">
      <div class="premise-main">
        <p class="premise-statement">The loop is the product: <strong>prompt, plan, patch, prove</strong>—with you checking every step.</p>
        <ol class="outcome-list">
          <li><span class="outcome-num">01</span><span>Explain what an agent is and where it fits in a coding workflow.</span></li>
          <li><span class="outcome-num">02</span><span>Write a scoped request with context, constraints, and a definition of done.</span></li>
          <li><span class="outcome-num">03</span><span>Read a diff and run real checks instead of trusting a summary.</span></li>
          <li><span class="outcome-num">04</span><span>Apply least privilege, protect secrets, and document a small build.</span></li>
        </ol>
      </div>
      <aside class="premise-side">
        <p class="side-label">Who it’s for</p>
        <ul class="side-list">
          <li>Beginners learning to code who want to use AI without copying code they don’t understand.</li>
          <li>Intermediate developers who want a repeatable workflow for reviewing agent changes.</li>
          <li>Students who need to finish a small project and understand what they submitted.</li>
        </ul>
        <p class="side-label side-label-spaced">What you’ll need</p>
        <ul class="side-list side-list-compact">
          <li>A computer and a browser.</li>
          <li>A code editor. VS Code is a good default, but any editor works.</li>
          <li>A project folder. You can start with a single static HTML file.</li>
          <li>Optional: Git/GitHub and access to an agent. You can read the concepts without either.</li>
        </ul>
        <p class="fine">The course uses English. It is aimed at beginner-to-intermediate learners and avoids assuming prior experience with AI agents.</p>
      </aside>
    </div>
  </div>
</section>

<section class="section home-loop" id="loop">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Live loop / 03</p>
      <h2>See one small task move through the loop.</h2>
      <p class="section-lede"><strong>Toy task:</strong> add a dark-mode toggle to a static study page. This is an illustrative example, not a real agent run.</p>
    </div>
    <div class="loop-meta" aria-hidden="true">
      <span>Illustrative run</span>
      <span>No real agent</span>
      <span>Four steps</span>
      <span>One human decision</span>
    </div>
    <div class="loop-lab" data-loop>
      <div class="loop-steps" role="group" aria-label="Agent loop stages">
        <button type="button" class="loop-step is-active" data-loop-step="0" aria-pressed="true">
          <span class="loop-num">01</span>
          <span class="loop-label">Prompt</span>
          <span class="loop-desc">One clear change.</span>
        </button>
        <button type="button" class="loop-step" data-loop-step="1" aria-pressed="false">
          <span class="loop-num">02</span>
          <span class="loop-label">Plan</span>
          <span class="loop-desc">Scope and permissions.</span>
        </button>
        <button type="button" class="loop-step" data-loop-step="2" aria-pressed="false">
          <span class="loop-num">03</span>
          <span class="loop-label">Patch</span>
          <span class="loop-desc">Edits and tool use.</span>
        </button>
        <button type="button" class="loop-step" data-loop-step="3" aria-pressed="false">
          <span class="loop-num">04</span>
          <span class="loop-label">Prove</span>
          <span class="loop-desc">Check and repeat.</span>
        </button>
      </div>

      <div class="loop-stage" aria-live="polite">
        <p class="stage-kicker" data-stage-kicker>Step 1 of 4</p>
        <h3 data-stage-title>Prompt</h3>
        <div class="stage-grid">
          <div>
            <h4>What you give the agent</h4>
            <p data-stage-input></p>
          </div>
          <div>
            <h4>What the agent does</h4>
            <p data-stage-action></p>
          </div>
          <div>
            <h4>What you check</h4>
            <p data-stage-check></p>
          </div>
        </div>
        <p class="iteration-note" data-iteration-note hidden></p>
      </div>

      <p class="loop-hint">Use Previous/Next or Play to step through the example.</p>

      <div class="loop-controls">
        <button type="button" class="btn btn-ghost small" data-loop-prev>Previous</button>
        <button type="button" class="btn btn-primary small" data-loop-next>Next step</button>
        <button type="button" class="btn btn-ghost small" data-loop-play>Play loop</button>
      </div>
    </div>
  </div>
</section>

<section class="section home-chapters">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Chapters / 04</p>
      <h2>Six short chapters, one habit you can reuse.</h2>
      <p class="section-lede">Start with Chapter I. Each chapter combines a short explanation, an example, and a small exercise. Use the Playbook when you need a checklist.</p>
    </div>
    <div class="module-list">
{module_row_home("I", "The Automaton", "What is agentic coding?", "Learn the difference between autocomplete, a chat assistant, and an agent—and why the loop changes how you work.", "Start here", "learn/01-what-is-agentic-coding.html")}
{module_row_home("II", "The Nervous System", "How an agent works", "Explore the model, context, tools, permissions, and the failure modes that come with giving an agent access to a project.", "Concepts", "learn/02-how-agents-work.html")}
{module_row_home("III", "The Directive", "Direct the agent", "Write clearer requests, choose useful context, set constraints, and define what “done” means before the agent starts.", "Prompting", "learn/03-direct-the-agent.html")}
{module_row_home("IV", "The Proof", "Check the work", "Read the diff, run real checks, reproduce the behavior, and treat the agent’s summary as a claim—not proof.", "Verification", "learn/04-check-the-work.html")}
{module_row_home("V", "The Ward", "Stay safe", "Use least privilege, protect secrets, work reversibly with Git, and decide when to approve, ask, or block.", "Safety", "learn/05-stay-safe.html")}
{module_row_home("VI", "The Forge", "Build something small", "Run the full loop on a small portfolio feature, then document what you asked, what changed, and what you verified.", "Capstone", "learn/06-build-something-small.html")}
    </div>
  </div>
</section>

<section class="section home-tools" id="tools">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Instruments / 05</p>
      <h2>Two instruments, two ecosystems.</h2>
      <p class="section-lede">This course uses Hermes Agent and Codex as examples. The workflow matters more than the brand.</p>
    </div>
    <div class="tools-pair">
      <article class="tool tool-feature">
        <p class="tool-label">Hermes Agent</p>
        <h3>Open-source and customizable</h3>
        <p>Hermes Agent is an open-source agent from Nous Research. It can run in several surfaces and is designed to be customized, with tools, memory, and skills depending on the setup. The open-source version is MIT-licensed; hosted plans and model access are separate.</p>
        <a class="text-link" href="https://hermesagent.com/" target="_blank" rel="noreferrer">Official Hermes site <span aria-hidden="true">↗</span></a>
      </article>
      <article class="tool tool-note">
        <p class="tool-label">Codex</p>
        <h3>OpenAI’s terminal coding agent</h3>
        <p>Codex is OpenAI’s coding agent. The CLI is terminal-first and can work inside a repository: inspect files, make changes, run commands, and help with reviews, with permission and sandbox controls. Other surfaces may offer different workflows.</p>
        <a class="text-link" href="https://learn.chatgpt.com/docs/codex/cli" target="_blank" rel="noreferrer">Official Codex CLI docs <span aria-hidden="true">↗</span></a>
      </article>
    </div>
    <p class="fine">Not a ranking. Different tools, ecosystems, and feature sets. Demo date: Dec 29, 2026; specific details will be checked against official docs before publication.</p>
  </div>
</section>

<section class="section home-exercises">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Field exercises / 06</p>
      <h2>Take it off the page.</h2>
      <p class="section-lede">The course explains the workflow. The Lab gives you more reps, and the Playbook gives you the checklists you’ll actually use.</p>
    </div>
    <div class="practice-pair">
      <article class="playbook-card playbook-feature">
        <p class="tool-label">Practice Lab</p>
        <h2>Try the loop.</h2>
        <p>Try the prompt coach, context triage, and prompt-repair examples. These are practice exercises, not a substitute for using a real tool on a real project.</p>
        <a class="btn btn-ghost small" href="lab.html">Open the Lab</a>
      </article>
      <article class="playbook-card playbook-side">
        <p class="tool-label">Playbook</p>
        <h2>Keep the checklist.</h2>
        <p>Copyable prompt templates and pre-flight, review, and safety checklists. Keep one beside you while you work.</p>
        <a class="btn btn-ghost small" href="playbook.html">Open the Playbook</a>
      </article>
    </div>
  </div>
</section>

<section class="section cta-section home-cta">
  <div class="wrap cta-inner">
    <div>
      <p class="eyebrow">Begin / 07</p>
      <h2>One small task. One clear loop.</h2>
      <p class="section-lede">Pick a tiny feature, scope it, and run the workflow. The Lab is there when you want more reps.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-primary" href="learn/01-what-is-agentic-coding.html">Start Chapter I</a>
      <a class="btn btn-ghost" href="lab.html">Open the Lab</a>
    </div>
  </div>
</section>

<section class="section home-notes">
  <div class="wrap">
    <div class="notes-grid">
      <div class="note">
        <span class="note-label">A note on trust</span>
        <p>This is a student-made educational project, not official documentation. It is not affiliated with Nous Research or OpenAI. Product details are general and change; check official docs before relying on them. If this guide conflicts with the official docs, follow the docs.</p>
      </div>
      <div class="note note-warning">
        <span class="note-label">Academic integrity</span>
        <p>Follow your school’s rules. Use AI as a learning aid, disclose it where required, and do not submit unreviewed agent output as your own. You are responsible for the code you submit.</p>
      </div>
    </div>
  </div>
</section>"""


# Learn index
learn_index = f"""<section class="page-header">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="../index.html">Home</a> <span aria-hidden="true">/</span> Learn
    </nav>
    <p class="eyebrow">The field guide</p>
        <h1>Learn agentic coding, one small loop at a time.</h1>
        <p class="lede">Six chapters take you from the basic mental model to a small capstone build. You will read short explanations, try small exercises, and practice the part that matters most: checking the work.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="01-what-is-agentic-coding.html">Start Chapter I</a>
      <a class="btn btn-ghost" href="../lab.html">Try the Lab</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The method</p>
            <h2>Read, try, reflect, repeat.</h2>
    </div>
    <ol class="steps">
      <li data-step="01"><strong>Read the short lesson.</strong> Each chapter explains one idea, with an example and a warning about the common failure mode.</li>
      <li data-step="02"><strong>Try the exercise.</strong> The quizzes and prompts are small on purpose. You should be able to finish one in a few minutes.</li>
      <li data-step="03"><strong>Use the tool on something small.</strong> Pick a tiny task, scope it, and run the loop. Do not start with a whole application.</li>
      <li data-step="04"><strong>Reflect.</strong> Ask: What did the agent do? What did I check? What would I do differently?</li>
    </ol>

    <div class="needs">
      <div><strong>A computer</strong><span>Any modern laptop or desktop. A phone is fine for reading, but not ideal for editing code.</span></div>
      <div><strong>A code editor</strong><span>VS Code is recommended. Any editor is fine.</span></div>
      <div><strong>Optional tools</strong><span>Git/GitHub and access to an agent. You can learn the concepts without either.</span></div>
    </div>

    <div class="note note-warning">
      <span class="note-label">Before you use a real agent</span>
      <p>Use a small, non-critical project first. Know what the agent can access, keep secrets out of the prompt, and make a backup or branch before it edits files. If you are unsure, ask for a plan before any changes.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Chapters</p>
            <h2>Choose your starting point.</h2>
            <p class="section-lede">Chapters build on each other, but each one stands well on its own. If you are new, start at Chapter I.</p>
    </div>
    <div class="module-list">
{module_row("I", "The Automaton", "What is agentic coding?", "Learn the difference between autocomplete, a chat assistant, and an agent—and why the loop changes how you work.", "Start here", "01-what-is-agentic-coding.html")}
{module_row("II", "The Nervous System", "How an agent works", "Explore the model, context, tools, permissions, and the failure modes that come with giving an agent access to a project.", "Concepts", "02-how-agents-work.html")}
{module_row("III", "The Directive", "Direct the agent", "Write clearer requests, choose useful context, set constraints, and define what “done” means before the agent starts.", "Prompting", "03-direct-the-agent.html")}
{module_row("IV", "The Proof", "Check the work", "Read the diff, run real checks, reproduce the behavior, and treat the agent’s summary as a claim—not proof.", "Verification", "04-check-the-work.html")}
{module_row("V", "The Ward", "Stay safe", "Use least privilege, protect secrets, work reversibly with Git, and decide when to approve, ask, or block.", "Safety", "05-stay-safe.html")}
{module_row("VI", "The Forge", "Build something small", "Run the full loop on a small portfolio feature, then document what you asked, what changed, and what you verified.", "Capstone", "06-build-something-small.html")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="note">
      <span class="note-label">A note on scope</span>
      <p>This course teaches a workflow, not a promise that any agent will get a task right. Agents can misunderstand requests, invent details, edit the wrong file, or miss context. The human review is part of the workflow, not an optional extra.</p>
    </div>
  </div>
</section>"""


# Tools page
tools_page = f"""<section class="page-header">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="index.html">Home</a> <span aria-hidden="true">/</span> Tools
    </nav>
    <p class="eyebrow">Instruments</p>
        <h1>Two instruments, two ecosystems.</h1>
    <p class="lede">Hermes Agent and Codex are both AI coding agents, but they come from different ecosystems and expose different workflows. Use the comparison to decide what fits your task, your access, and your risk tolerance.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="learn/01-what-is-agentic-coding.html">Start with the concepts</a>
      <a class="btn btn-ghost" href="#comparison">Compare the tools</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">At a glance</p>
      <h2>What each one is.</h2>
    </div>
    <div class="tool-grid">
      <article class="tool">
        <p class="tool-label">Hermes Agent</p>
        <h3>Open-source and customizable</h3>
        <p>Hermes Agent is an open-source agent from Nous Research. The official site describes it as a self-improving agent that can run across several surfaces, with persistent memory, skills, automation, delegation, and sandboxing depending on the setup. The open-source version is MIT-licensed; hosted plans and model access are separate.</p>
        <a class="text-link" href="https://hermesagent.com/" target="_blank" rel="noreferrer">Official Hermes site <span aria-hidden="true">↗</span></a>
      </article>
      <article class="tool">
        <p class="tool-label">Codex</p>
        <h3>OpenAI’s terminal coding agent</h3>
        <p>Codex is OpenAI’s coding agent. The CLI is terminal-first and can inspect a repository, make changes, run commands, and help with reviews. It has permission and sandbox controls, and it can be used interactively or in scripted/automated workflows. Other surfaces may offer different workflows.</p>
        <a class="text-link" href="https://learn.chatgpt.com/docs/codex/cli" target="_blank" rel="noreferrer">Official Codex CLI docs <span aria-hidden="true">↗</span></a>
      </article>
    </div>
  </div>
</section>

<section class="section" id="comparison">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Comparison</p>
      <h2>Compare on the things you’ll actually feel.</h2>
      <p class="section-lede">This is a high-level comparison, not a feature-complete audit. Check the current official docs and plan pages before you rely on any specific capability.</p>
    </div>
    <div class="table-wrap">
      <table>
        <caption class="visually-hidden">High-level comparison of Hermes Agent and Codex</caption>
        <thead>
          <tr>
            <th scope="col">Question</th>
            <th scope="col">Hermes Agent</th>
            <th scope="col">Codex</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Who makes it?</th>
            <td>Nous Research; open-source under MIT, with hosted/paid options.</td>
            <td>OpenAI; commercial product with different access options.</td>
          </tr>
          <tr>
            <th scope="row">Where does it run?</th>
            <td>Multiple surfaces, including web, desktop, mobile, and CLI, depending on the setup/plan.</td>
            <td>The CLI is terminal-first; other surfaces may offer different workflows.</td>
          </tr>
          <tr>
            <th scope="row">What is it good for?</th>
            <td>General agentic work, automation, multi-surface access, and customization depending on the setup.</td>
            <td>Coding and repository work: inspecting files, editing, running commands, and reviews.</td>
          </tr>
          <tr>
            <th scope="row">How customizable is it?</th>
            <td>Designed around customization, skills, memory, and extensions depending on the setup.</td>
            <td>Skills, plugins, MCP, commands, and automation depending on the surface and configuration.</td>
          </tr>
          <tr>
            <th scope="row">Permissions and isolation?</th>
            <td>Depends on the runtime and configuration; use least privilege and check the sandbox/approval options.</td>
            <td>Permission and sandbox controls are part of the workflow; choose the least access that fits the task.</td>
          </tr>
          <tr>
            <th scope="row">What should I verify?</th>
            <td colspan="2">Current docs, plan limits, data handling, model/version behavior, approval prompts, and what the tool can access in your environment.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="section-head">
      <p class="eyebrow">How to choose</p>
      <h2>Start with the task, not the brand.</h2>
    </div>
    <ol class="steps">
      <li data-step="01"><strong>Name the task.</strong> Is it a one-off explanation, a small repo change, a repeated workflow, or an automation?</li>
      <li data-step="02"><strong>Check access and cost.</strong> Do you have a plan, account, or environment that supports the workflow you need?</li>
      <li data-step="03"><strong>Check the access boundary.</strong> What files, commands, and network access can it use? Can you keep it read-only when that is enough?</li>
      <li data-step="04"><strong>Try a tiny task.</strong> Use the same small task in both tools if you can. Compare the diff, the explanations, and how easy it is to review.</li>
      <li data-step="05"><strong>Pick the one that fits the workflow.</strong> The best tool is the one you can supervise, review, and recover from.</li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Before you rely on it</p>
      <h2>Verify the edges.</h2>
    </div>
    <ul class="checklist">
      <li>What can the agent read, write, and execute in your environment?</li>
      <li>What approval prompts or sandbox boundaries apply?</li>
      <li>What data is sent to a model provider, and what is the retention policy?</li>
      <li>Which model/version is active, and how do you change or check it?</li>
      <li>What happens when the task is ambiguous, the context is missing, or the tool fails?</li>
      <li>How do you review the diff, run checks, and recover if something goes wrong?</li>
    </ul>
    <div class="note">
      <span class="note-label">Official sources</span>
      <p><a href="https://hermesagent.com/" target="_blank" rel="noreferrer">Hermes Agent official site</a> · <a href="https://learn.chatgpt.com/docs/codex/cli" target="_blank" rel="noreferrer">Codex CLI docs</a> · <a href="https://learn.chatgpt.com/docs/developer-commands" target="_blank" rel="noreferrer">Codex developer commands</a></p>
    </div>
  </div>
</section>"""


# Lab page
lab_page = f"""<section class="page-header">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="index.html">Home</a> <span aria-hidden="true">/</span> Lab
    </nav>
    <p class="eyebrow">Field exercises</p>
        <h1>Practice the loop with smaller reps.</h1>
    <p class="lede">The Lab is for practice, not performance. Use the prompt coach and context triage to build the habit of scoping before you delegate. These examples are illustrative; no agent is run for you.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="#coach">Open the prompt coach</a>
      <a class="btn btn-ghost" href="#triage">Try context triage</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What to practice</p>
      <h2>Small reps that build useful habits.</h2>
    </div>
    <ul class="prose" style="max-width: 78ch;">
      <li>Turning a vague wish into one outcome with a clear success check.</li>
      <li>Choosing the right context without dumping everything or exposing secrets.</li>
      <li>Noticing when a request is too broad for one safe step.</li>
      <li>Checking your work before and after an agent acts.</li>
    </ul>
  </div>
</section>

<section class="section" id="coach">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Exercise 01</p>
      <h2>Prompt coach</h2>
      <p class="section-lede">Fill in the pieces of a request. The coach gives rule-based feedback and a copyable prompt. It is not an AI judge and it does not know your project.</p>
    </div>
    <div class="exercise" data-prompt-coach>
      <form class="coach" data-coach-form>
        <div class="field">
          <label for="coach-goal">Goal</label>
          <textarea id="coach-goal" data-field="goal" placeholder="Name one outcome you want."></textarea>
          <small>One outcome is easier to check than several.</small>
        </div>
        <div class="field">
          <label for="coach-context">Context</label>
          <textarea id="coach-context" data-field="context" placeholder="What should the agent know? Files, error messages, constraints on the environment."></textarea>
          <small>Include what is relevant. Do not paste secrets.</small>
        </div>
        <div class="field">
          <label for="coach-constraints">Constraints</label>
          <textarea id="coach-constraints" data-field="constraints" placeholder="What should it not change? Any style, dependency, or scope limits?"></textarea>
        </div>
        <div class="field">
          <label for="coach-success">Definition of done</label>
          <textarea id="coach-success" data-field="success" placeholder="How will you know it works?"></textarea>
          <small>Make it testable: a behavior, a command, or a check.</small>
        </div>
        <div class="field">
          <label for="coach-example">Example (optional)</label>
          <textarea id="coach-example" data-field="example" placeholder="An example input/output or a reference."></textarea>
        </div>
        <div class="coach-actions">
          <button type="submit" class="btn btn-primary small">Build my prompt</button>
          <button type="button" class="btn btn-ghost small" data-coach-example>Use an example</button>
        </div>
      </form>

      <div class="coach-output" data-coach-output hidden>
        <h3>Your prompt</h3>
        <p class="coach-prompt" data-coach-prompt></p>
        <p class="coach-feedback" data-coach-feedback></p>
        <button type="button" class="copy-btn" data-coach-copy>Copy prompt</button>
      </div>
    </div>
  </div>
</section>

<section class="section" id="triage">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Exercise 02</p>
      <h2>Context triage</h2>
      <p class="section-lede">You want help debugging a page load error. Choose what to include in the request. More context is not always better context.</p>
    </div>
    <div class="exercise">
      <form data-context-triage>
        <div class="issue-list">
          <label><input type="checkbox" value="readme"> <span><strong>README and setup notes</strong><span>Useful for project conventions and how to run the site.</span></span></label>
          <label><input type="checkbox" value="source"> <span><strong>The relevant source file</strong><span>The file that controls the failing behavior.</span></span></label>
          <label><input type="checkbox" value="error"> <span><strong>The actual error text</strong><span>Copy the error and the steps that reproduce it. Avoid unrelated logs.</span></span></label>
          <label><input type="checkbox" value="full-repo"> <span><strong>A full repository dump</strong><span>Usually too much; it can bury the relevant context.</span></span></label>
          <label><input type="checkbox" value="env"> <span><strong>The .env file</strong><span>Do not paste secrets. Use a placeholder or a safe test value.</span></span></label>
          <label><input type="checkbox" value="personal-notes"> <span><strong>Unrelated personal notes</strong><span>Not relevant to the bug; keep personal data out of the prompt.</span></span></label>
        </div>
        <div class="coach-actions">
          <button type="submit" class="btn btn-primary small" data-context-submit>Review my context</button>
          <button type="button" class="btn btn-ghost small" data-context-reset>Reset</button>
        </div>
        <p class="quiz-feedback" data-context-status aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Prompt repair</p>
      <h2>Three prompts to sharpen.</h2>
    </div>
    <div class="prose" style="max-width: 82ch;">
      <h3>1. “Make my site better.”</h3>
      <p><strong>Why it’s vague:</strong> “Better” has no definition, and the agent does not know what to touch.</p>
      <p><strong>Sharper:</strong> “Add a visible skip-link to the header in index.html. It should appear on keyboard focus, move focus to the main content, and not change the visual layout for mouse users. Check it with a keyboard.”</p>

      <h3>2. “Fix the bug.”</h3>
      <p><strong>Why it’s vague:</strong> There is no reproduction, expected behavior, or scope.</p>
      <p><strong>Sharper:</strong> “The quiz form submits but the score stays at zero. Repro: open quiz.html, select two answers, click Submit. Expected: the score updates. Actual: nothing changes. Please inspect the submit handler and the score update, and suggest a minimal fix. Do not change the question text.”</p>

      <h3>3. “Add tests.”</h3>
      <p><strong>Why it’s vague:</strong> It does not say what should be covered or what quality bar you need.</p>
      <p><strong>Sharper:</strong> “Add unit tests for the score calculation in quiz.js. Cover zero answers, one answer, all answers, and an empty state. Do not test the UI. Run the tests and report any failures.”</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="note">
      <span class="note-label">How the Lab works</span>
      <p>These exercises run in your browser. They do not call an AI model and they do not access your files. The feedback is rule-based and is meant to teach the shape of a good request, not to judge your code.</p>
    </div>
  </div>
</section>"""


# Playbook page
playbook_page = f"""<section class="page-header">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="index.html">Home</a> <span aria-hidden="true">/</span> Playbook
    </nav>
    <p class="eyebrow">Field manual</p>
        <h1>Keep the workflow beside you.</h1>
    <p class="lede">Copy the prompt template. Run the pre-flight check. Read the diff. Use the safety check before the agent touches anything important.</p>
    <div class="hero-actions">
      <button type="button" class="btn btn-primary" data-print>Print this page</button>
      <a class="btn btn-ghost" href="learn/04-check-the-work.html">Review the work</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="playbook-grid">
      <article class="playbook-card">
        <h2>Prompt template</h2>
        <p>Use this as a starting point, not a form to fill in blindly.</p>
        <pre id="prompt-template"><code>Task: &lt;one outcome&gt;

Context:
- Project/files:
- Error or expected behavior:
- How to run it:

Constraints:
- Scope:
- Do not change:
- Dependencies/style:

Definition of done:
- Check 1:
- Check 2:

Optional example:
-</code></pre>
        <div class="copy-row">
          <span class="fine">Copy the template</span>
          <button type="button" class="btn btn-ghost small" data-copy-target="#prompt-template">Copy</button>
        </div>
      </article>

      <article class="playbook-card">
        <h2>Pre-flight</h2>
        <ul class="checklist">
          <li>Is the goal one outcome?</li>
          <li>Do I have the relevant context?</li>
          <li>Is the scope small and reversible?</li>
          <li>Do I know what the agent can access?</li>
          <li>Is there a branch, checkpoint, or backup?</li>
          <li>Is the success criterion testable?</li>
          <li>Are secrets out of the prompt?</li>
        </ul>
      </article>

      <article class="playbook-card">
        <h2>Review</h2>
        <ul class="checklist">
          <li>Read the diff before reading the summary.</li>
          <li>Does it change only what was asked?</li>
          <li>Do the tests cover the new behavior?</li>
          <li>Did I reproduce the original issue?</li>
          <li>Are there edge cases or broken callers?</li>
          <li>Any secrets, debug code, or unrelated edits?</li>
          <li>Do I need to run the app manually?</li>
        </ul>
      </article>

      <article class="playbook-card">
        <h2>Safety</h2>
        <ul class="checklist">
          <li>Is this read-only, workspace-write, or something riskier?</li>
          <li>Is this command reversible?</li>
          <li>Is there a backup or clean working tree?</li>
          <li>Am I touching .env, credentials, or personal data?</li>
          <li>Would a force-push or reset affect others?</li>
          <li>Can I explain every change before I commit it?</li>
        </ul>
      </article>

      <article class="playbook-card">
        <h2>After the work</h2>
        <ul class="checklist">
          <li>Does the app work in the real flow, not just the test?</li>
          <li>Did I check accessibility, performance, or security where relevant?</li>
          <li>Are the commit messages and notes clear?</li>
          <li>What would I do differently next time?</li>
          <li>What should I document for the next person?</li>
        </ul>
      </article>

      <article class="playbook-card">
        <h2>Reflection</h2>
        <p>Answer in a few sentences:</p>
        <p>What did the agent do well? What did it miss? What did I verify? What would I scope differently next time?</p>
      </article>
    </div>
  </div>
</section>"""


# Glossary page
glossary_page = f"""<section class="page-header">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="index.html">Home</a> <span aria-hidden="true">/</span> Glossary
    </nav>
    <p class="eyebrow">Lexicon</p>
        <h1>A plain-language lexicon.</h1>
    <p class="lede">Use this as a quick reference. Definitions are intentionally simple; for product-specific behavior, use the official docs.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="glossary-tools">
      <label class="visually-hidden" for="glossary-search">Filter glossary terms</label>
      <input id="glossary-search" type="search" placeholder="Filter terms…" data-glossary-filter>
      <p class="fine">Type a term, tool, or concept.</p>
    </div>

    <ul class="terms">
      <li data-term><dl><dt>Agent</dt><dd>A system that can pursue a goal using tools and feedback, often in a loop, rather than only returning a single answer.</dd></dl></li>
      <li data-term><dl><dt>Agentic coding</dt><dd>Using an AI agent to help plan, inspect, edit, run, and debug software, with human oversight.</dd></dl></li>
      <li data-term><dl><dt>Autocomplete</dt><dd>A suggestion feature that predicts text or code as you type. It is usually not an agent that edits and runs things.</dd></dl></li>
      <li data-term><dl><dt>Chat assistant</dt><dd>A conversational tool that answers questions or produces text, including code. It may not take actions in your project unless it is integrated with tools.</dd></dl></li>
      <li data-term><dl><dt>Tool call</dt><dd>A request from an agent to use an external capability, such as reading a file, running a command, or searching the web.</dd></dl></li>
      <li data-term><dl><dt>Context</dt><dd>The information available to the model at a given time, such as instructions, the user request, files, and tool outputs.</dd></dl></li>
      <li data-term><dl><dt>Context window</dt><dd>The limit on how much information a model can use at once. Large contexts are not automatically better.</dd></dl></li>
      <li data-term><dl><dt>Prompt</dt><dd>The instruction or input you give an AI system. A good prompt usually includes goal, context, constraints, and a success check.</dd></dl></li>
      <li data-term><dl><dt>Prompt craft</dt><dd>The practice of writing clear, specific requests and improving them based on the result.</dd></dl></li>
      <li data-term><dl><dt>Plan</dt><dd>The proposed approach for a task, including scope, steps, and possible risks.</dd></dl></li>
      <li data-term><dl><dt>Patch</dt><dd>A change to files or code. In this course, it is the step where an agent may apply edits.</dd></dl></li>
      <li data-term><dl><dt>Diff</dt><dd>The difference between two versions of a file or project, often shown as additions and removals.</dd></dl></li>
      <li data-term><dl><dt>Test</dt><dd>A check that runs code and verifies an expectation. Tests can be incomplete or wrong, so they are evidence, not absolute proof.</dd></dl></li>
      <li data-term><dl><dt>Assertion</dt><dd>A statement in a test that something should be true, such as a value, an error, or a behavior.</dd></dl></li>
      <li data-term><dl><dt>Hallucination</dt><dd>An output that sounds confident but is not grounded in the available facts or tools. Verify important claims.</dd></dl></li>
      <li data-term><dl><dt>Permission</dt><dd>An approval or scope limit that decides what an agent is allowed to do, such as reading or writing files or running commands.</dd></dl></li>
      <li data-term><dl><dt>Sandbox</dt><dd>An isolated environment that limits what a process can access or change.</dd></dl></li>
      <li data-term><dl><dt>Least privilege</dt><dd>Giving an agent or process only the access it needs to complete a task, no more.</dd></dl></li>
      <li data-term><dl><dt>Checkpoint</dt><dd>A saved state you can return to, such as a Git commit or a backup.</dd></dl></li>
      <li data-term><dl><dt>Commit</dt><dd>A saved snapshot of changes in a Git repository, usually with a message.</dd></dl></li>
      <li data-term><dl><dt>Branch</dt><dd>An independent line of work in Git, useful for making changes without affecting the main version.</dd></dl></li>
      <li data-term><dl><dt>Pull request</dt><dd>A request to review and merge changes from one branch into another.</dd></dl></li>
      <li data-term><dl><dt>CI</dt><dd>Continuous integration: automated checks that run when changes are submitted, often tests and linting.</dd></dl></li>
      <li data-term><dl><dt>Lint</dt><dd>Automated checks for style or common issues in code.</dd></dl></li>
      <li data-term><dl><dt>Refactor</dt><dd>Changing code structure without changing its behavior, ideally supported by tests.</dd></dl></li>
      <li data-term><dl><dt>Edge case</dt><dd>An input or situation at the boundaries of normal use that can reveal bugs.</dd></dl></li>
      <li data-term><dl><dt>Regression</dt><dd>A new bug introduced by a change, sometimes in behavior that used to work.</dd></dl></li>
      <li data-term><dl><dt>Human in the loop</dt><dd>A person stays involved at key points to review, approve, or block work.</dd></dl></li>
      <li data-term><dl><dt>Guardrail</dt><dd>A constraint or check that keeps an agent within acceptable boundaries.</dd></dl></li>
      <li data-term><dl><dt>Model</dt><dd>The AI system that generates or analyzes content. The agent runtime decides how to use the model and tools.</dd></dl></li>
      <li data-term><dl><dt>Runtime</dt><dd>The program that runs the agent, handles tool calls, and enforces permissions or sandboxes.</dd></dl></li>
      <li data-term><dl><dt>Session</dt><dd>A bounded conversation or working context that may include history and files.</dd></dl></li>
      <li data-term><dl><dt>Memory</dt><dd>Information an agent keeps or retrieves across interactions, depending on the tool and configuration.</dd></dl></li>
    </ul>
  </div>
</section>"""


# Module 01
m01 = f"""<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Tell the difference between autocomplete, a chat assistant, and an agent.</li>
  <li>Explain what “agentic coding” means in plain language.</li>
  <li>Recognize why human review is part of the workflow.</li>
</ul>
</section>

<section id="three-kinds">
<h2>Three kinds of help</h2>
<p>AI tools can sound similar from the outside. The useful question is not “Is it AI?” but “What can it actually do, and what do I still have to do?”</p>

<div class="table-wrap">
  <table>
    <caption class="visually-hidden">Comparison of autocomplete, chat assistants, and agents</caption>
    <thead>
      <tr>
        <th scope="col">Kind of help</th>
        <th scope="col">What it usually does</th>
        <th scope="col">What it usually does not do by itself</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Autocomplete</th>
        <td>Suggests the next text or code as you type.</td>
        <td>Edit files, run tests, or pursue a multi-step goal.</td>
      </tr>
      <tr>
        <th scope="row">Chat assistant</th>
        <td>Answers questions, explains code, or generates a draft in chat.</td>
        <td>Usually does not change your project unless it is connected to tools.</td>
      </tr>
      <tr>
        <th scope="row">Agent</th>
        <td>Can use tools, work through a loop, and take actions such as reading files, editing, or running commands—within its permissions.</td>
        <td>Is not automatically correct, safe, or appropriate for every task. It still needs review.</td>
      </tr>
    </tbody>
  </table>
</div>

<p>The boundary is not always crisp. A chat assistant can be connected to tools, and an editor can include both completion and agent features. Look at what the tool can access and what it is allowed to do.</p>
</section>

<section id="agentic">
<h2>What “agentic” means</h2>
<p>“Agentic” describes a system that tries to accomplish a goal by taking actions, not just by producing text. In coding, that often means a loop: the agent gets a goal, uses tools or forms a plan, acts, observes the result, and adjusts.</p>
<p>The loop can look like this:</p>
<ol class="steps">
  <li data-step="01"><strong>Prompt:</strong> you state a goal, some context, and what done looks like.</li>
  <li data-step="02"><strong>Plan:</strong> the agent decides on an approach, or asks a question when the request is too ambiguous.</li>
  <li data-step="03"><strong>Patch:</strong> it reads or edits files, runs commands, or uses another tool—subject to permissions.</li>
  <li data-step="04"><strong>Prove:</strong> you or the agent runs checks; you inspect the result and decide whether to repeat or stop.</li>
</ol>
<p>The loop is not magic. It is a way to organize work. The human stays in the loop at the points that matter.</p>
</section>

<section id="example">
<h2>A small example</h2>
<div class="example">
  <p class="example-label">Same wish, different scope</p>
  <p><strong>“Fix my site.”</strong> This gives the agent almost nothing to check. It might change many files, make assumptions, or “fix” something that was not broken.</p>
  <p><strong>“Add a dark-mode toggle to the static study page. Keep the current layout. Use CSS variables. The toggle should persist after reload and work with a keyboard.”</strong> This is still a small request, but it has a goal, constraints, and a way to check the result.</p>
</div>
<p>The second request is not perfect, but it gives you and the agent a shared target. That is the point.</p>
</section>

<section id="limits">
<h2>What it is not</h2>
<ul>
  <li>It is not an autopilot. You remain responsible for the result.</li>
  <li>It is not a substitute for understanding. If you cannot explain the change, you are not ready to ship it.</li>
  <li>It is not guaranteed to be correct. It can misunderstand, invent details, or miss context.</li>
  <li>It is not automatically safe. Access to files and commands is a real capability, not a decorative feature.</li>
</ul>
<div class="note note-warning">
  <span class="note-label">Watch out</span>
  <p>A confident summary is not evidence. The agent may say “done” while the tests are unrelated, the diff touches unexpected files, or the real workflow still fails. Check the work yourself.</p>
</div>
</section>

<section id="quick-check">
<h2>Quick check</h2>

<div class="quiz" data-quiz data-correct-feedback="Correct. Autocomplete is mainly predicting likely text or code." data-incorrect-feedback="Not quite. Autocomplete is a suggestion feature; it is not automatically editing files and running checks.">
  <p class="quiz-question">A suggestion appears as you type in an editor. What is it mostly doing?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">Predicting likely text or code.</button>
    <button type="button" data-answer="incorrect">Reading and editing your files.</button>
    <button type="button" data-answer="incorrect">Running your test suite.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>

<div class="quiz" data-quiz data-correct-feedback="Correct. A chat assistant mainly produces text, such as an explanation or a draft." data-incorrect-feedback="Not quite. A chat assistant is mainly conversational; it does not necessarily change your project.">
  <p class="quiz-question">You ask a chatbot to explain a code sample. What is it mainly doing?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">Producing an explanation in chat.</button>
    <button type="button" data-answer="incorrect">Applying a patch to your repository.</button>
    <button type="button" data-answer="incorrect">Provisioning a cloud machine.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>

<div class="quiz" data-quiz data-correct-feedback="Correct. Reading, editing, and running checks are actions that can form an agent loop." data-incorrect-feedback="Not quite. An agent can take actions through tools. A single line suggestion is a different level of help.">
  <p class="quiz-question">It reads a file, proposes a change, edits the file, and runs the tests. What is it doing?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">Acting as an agent within a loop.</button>
    <button type="button" data-answer="incorrect">Only completing the next line.</button>
    <button type="button" data-answer="incorrect">Only formatting your code.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Write one agentic task</h2>
  <p>Choose a small task you could imagine delegating. Write it in three lines:</p>
  <ol>
    <li><strong>Goal:</strong> one outcome you want.</li>
    <li><strong>Context:</strong> what the agent needs to know.</li>
    <li><strong>Done:</strong> how you would check it.</li>
  </ol>
  <p>Do not use real secrets or private data. If you are not using a tool yet, that is fine—the goal is to practice the shape of the request.</p>
  <div class="note">
    <span class="note-label">Reflect</span>
    <p>What did you leave out? What would the agent guess wrong? What is the smallest first step?</p>
  </div>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>Autocomplete, chat assistants, and agents can overlap; the important question is what actions the tool can take.</li>
    <li>Agentic coding is a loop of goals, actions, observations, and checks.</li>
    <li>A clear scope and a real verification step matter more than a confident-sounding answer.</li>
    <li>You stay accountable for the work.</li>
  </ol>
</div>"""

m02 = f"""<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Describe the main parts of an agent: model, context, tools, loop, and permissions.</li>
  <li>Explain why context and access control matter.</li>
  <li>Recognize common failure modes and a sensible next check.</li>
</ul>
</section>

<section id="short">
<h2>The short version</h2>
<div class="note">
  <span class="note-label">The short version</span>
  <p>An agent is a loop around a model. The model helps decide what to do or say; the runtime handles tools, permissions, and the working context. The agent acts, observes, and adjusts. You provide the goal and stay responsible for the result.</p>
</div>
</section>

<section id="pieces">
<h2>The pieces</h2>
<ul>
  <li><strong>Model:</strong> the AI system that helps generate or analyze content. It does not directly know what files exist unless the runtime gives it that context.</li>
  <li><strong>Context:</strong> the information available at a moment—instructions, the request, files, tool outputs, and relevant history. More context is not automatically better; relevance and privacy matter.</li>
  <li><strong>Tools:</strong> capabilities the agent can use, such as reading a file, searching, running a command, or editing a file. Each tool has a scope and often a permission check.</li>
  <li><strong>Runtime:</strong> the program that runs the agent, handles tool calls, and enforces boundaries. It is where permissions and sandboxes usually live.</li>
  <li><strong>Loop:</strong> the cycle of planning, acting, observing, and adjusting. It may repeat several times.</li>
  <li><strong>Permissions:</strong> the rules that decide what the agent can do. Read-only, workspace-write, and broader access are different levels of risk.</li>
</ul>
</section>

<section id="loop">
<h2>The loop</h2>
<ol class="steps">
  <li data-step="01"><strong>Plan:</strong> interpret the goal and decide a first approach. Ask for clarification when the request is too ambiguous.</li>
  <li data-step="02"><strong>Act:</strong> use a tool or edit a file, subject to permissions.</li>
  <li data-step="03"><strong>Observe:</strong> read the output, error, test result, or file state.</li>
  <li data-step="04"><strong>Adjust:</strong> continue, fix, or ask the human. Repeat until the goal is met or you stop.</li>
</ol>
<p>A useful agent does not just “keep going.” It should have stopping conditions and a reason to ask for help. A loop that repeats without new information is not progress.</p>
</section>

<section id="failures">
<h2>When it goes wrong</h2>
<ul>
  <li><strong>Wrong file:</strong> the agent edits something plausible but not the file that controls the behavior.</li>
  <li><strong>Invented API:</strong> it uses a function, flag, or library that does not exist or has changed.</li>
  <li><strong>Unrelated diff:</strong> it fixes the symptom and also reformats or rewrites unrelated code.</li>
  <li><strong>Test blind spot:</strong> the tests pass because they do not cover the real workflow.</li>
  <li><strong>Over-engineering:</strong> it adds abstractions or dependencies to solve a small problem.</li>
  <li><strong>Irreversible action:</strong> it runs something destructive or pushes somewhere it should not.</li>
  <li><strong>Loop without progress:</strong> it retries the same failing approach with little new information.</li>
</ul>
<div class="note note-warning">
  <span class="note-label">Design implication</span>
  <p>Most of these are caught by review, small steps, real checks, and permissions—not by asking the agent to “be careful.” Build the guardrails into the workflow.</p>
</div>
</section>

<section id="context">
<h2>Context triage</h2>
<p>Give the agent what it needs, not everything you have. For a bug, a useful context set might be the README, the relevant source file, and the actual error message. Avoid a full repository dump, secrets, and unrelated personal notes.</p>
<div class="note">
  <span class="note-label">Good context</span>
  <p>Relevant file, exact error or expected behavior, project conventions, and the constraint that matters. <strong>Bad context:</strong> `.env` contents, an entire repo pasted into chat, or unrelated personal data.</p>
</div>
</section>

<section id="quick-check">
<h2>Quick check</h2>

<div class="quiz" data-quiz data-correct-feedback="Correct. The runtime is usually where tool calls and permissions are handled." data-incorrect-feedback="Not quite. The model helps produce decisions or text; the runtime often handles tools and permissions.">
  <p class="quiz-question">Which part usually decides whether a tool call is allowed?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">The agent runtime and its permission rules.</button>
    <button type="button" data-answer="incorrect">The model’s confidence score.</button>
    <button type="button" data-answer="incorrect">The font size of the prompt.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>

<div class="quiz" data-quiz data-correct-feedback="Correct. A passing test can still miss the real workflow or an important edge case." data-incorrect-feedback="Not quite. Tests are evidence, but they can be incomplete or assert the wrong thing.">
  <p class="quiz-question">The agent says all tests pass, but the feature still does not work. What is a reasonable next step?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">Reproduce the real workflow and check what the tests do or do not cover.</button>
    <button type="button" data-answer="incorrect">Assume the tests are wrong and delete them.</button>
    <button type="button" data-answer="incorrect">Ask the agent to sound more confident.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>

<div class="quiz" data-quiz data-correct-feedback="Correct. A loop should have a reason to continue and a reason to stop or ask." data-incorrect-feedback="Not quite. A loop without new information or a stopping condition can spin.">
  <p class="quiz-question">Why is an endless loop a problem?</p>
  <div class="quiz-options">
    <button type="button" data-answer="correct">It can consume time without producing verified progress.</button>
    <button type="button" data-answer="incorrect">It always deletes your files.</button>
    <button type="button" data-answer="incorrect">It makes the code impossible to read.</button>
  </div>
  <p class="quiz-feedback" data-quiz-feedback aria-live="polite"></p>
  <button type="button" class="text-link" data-quiz-reset>Reset</button>
</div>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Trace one task</h2>
  <p>Pick a simple task, such as adding a link to a page. Write down:</p>
  <ol>
    <li>What the agent would need to know.</li>
    <li>Which tool calls it might make.</li>
    <li>What permission it would need.</li>
    <li>How you would prove the result.</li>
    <li>One failure mode and a guardrail.</li>
  </ol>
  <p>If you are using an agent, start with a read-only or small-write task. If you are not, the exercise is still useful as a mental model.</p>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>An agent is a loop around a model, with tools, context, and permissions.</li>
    <li>Context should be relevant and safe; more is not always better.</li>
    <li>Failures are expected. The workflow should make them visible and recoverable.</li>
    <li>Permissions and stopping conditions are part of the design.</li>
  </ol>
</div>"""

# Module 03
m03 = f"""<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Write a request with a goal, useful context, constraints, and a definition of done.</li>
  <li>Choose context that is relevant and safe to share.</li>
  <li>Decide when to ask for a plan before the agent acts.</li>
</ul>
</section>

<section id="why">
<h2>Why the first request matters</h2>
<p>A vague request gives the agent room to fill gaps with assumptions. Those assumptions may be reasonable, but they may not match what you want. The earlier you make the goal and constraints clear, the easier it is to review a small result.</p>
<p>This does not mean every request must be a formal specification. It means the important parts should be explicit enough that you can tell whether the work is done.</p>
</section>

<section id="shape">
<h2>A useful shape</h2>
<div class="example">
  <p class="example-label">A practical request shape</p>
  <p><strong>Goal:</strong> one outcome you want.</p>
  <p><strong>Context:</strong> the files, error, or behavior the agent needs.</p>
  <p><strong>Constraints:</strong> scope, style, dependencies, and what not to change.</p>
  <p><strong>Definition of done:</strong> how you will check it.</p>
  <p><strong>Example:</strong> optional, but useful for format or expected behavior.</p>
</div>
<p>You can use this shape in a chat message or a file. A short request is fine; the important thing is that the key details are not missing.</p>
</section>

<section id="example-compare">
<h2>Before and after</h2>
<div class="example">
  <p class="example-label">Vague</p>
  <p>“Make my portfolio better.”</p>
  <p><strong>Why it is hard to check:</strong> “Better” could mean design, speed, content, or accessibility. The agent might change a lot and you may not know what to review.</p>
</div>
<div class="example">
  <p class="example-label">Sharper</p>
  <p>“Add a skip-link to the header in index.html. It should appear on keyboard focus, move focus to the main content, and not change the visual layout for mouse users. Do not change the navigation links. Check it with a keyboard and on a narrow screen.”</p>
  <p><strong>Why it is easier to check:</strong> it names the file, the behavior, the constraints, and the checks. It is still small enough to review.</p>
</div>
</section>

<section id="context">
<h2>Context: what to include</h2>
<ul>
  <li>The relevant file or a small excerpt, not the whole repository by default.</li>
  <li>The exact error, expected behavior, and steps to reproduce.</li>
  <li>Project conventions: how to run it, how tests work, and the style you want.</li>
  <li>The constraint that matters: “do not change the API,” “no new dependencies,” “keep the layout.”</li>
</ul>
<div class="note note-warning">
  <span class="note-label">Do not paste</span>
  <p>API keys, passwords, private tokens, `.env` contents, or personal data. If the agent needs a value, use a placeholder or a safe test value. Assume anything you paste may be included in the model context.</p>
</div>
</section>

<section id="plan">
<h2>Plan-first vs act-first</h2>
<p>For a small, low-risk change, you can ask for a direct edit and review the diff. For a larger or riskier task, ask for a plan first. A plan can reveal missing context, scope creep, or a permission problem before files change.</p>
<ul>
  <li><strong>Plan first:</strong> multi-file changes, migrations, shared code, uncertain requirements, or destructive commands.</li>
  <li><strong>Act first:</strong> a tiny, reversible edit in a clean branch, with a clear success check.</li>
</ul>
<p>If the agent starts acting before you agree on the approach, you can stop it or ask it to switch to planning. The workflow is yours to control.</p>
</section>

<section id="prompt-coach">
<h2>Try the prompt coach</h2>
<div class="exercise" data-prompt-coach>
  <p class="exercise-kicker">Exercise</p>
  <h2>Build a clearer request</h2>
  <p>Fill in the pieces. The coach will show a copyable prompt and point out missing core sections. It uses rule-based feedback; it is not an AI judge.</p>
  <form class="coach" data-coach-form>
    <div class="field">
      <label for="coach-goal-03">Goal</label>
      <textarea id="coach-goal-03" data-field="goal" placeholder="Name one outcome you want."></textarea>
    </div>
    <div class="field">
      <label for="coach-context-03">Context</label>
      <textarea id="coach-context-03" data-field="context" placeholder="Files, errors, or behavior the agent should know."></textarea>
    </div>
    <div class="field">
      <label for="coach-constraints-03">Constraints</label>
      <textarea id="coach-constraints-03" data-field="constraints" placeholder="Scope, style, dependencies, files to avoid."></textarea>
    </div>
    <div class="field">
      <label for="coach-success-03">Definition of done</label>
      <textarea id="coach-success-03" data-field="success" placeholder="How will you know it works?"></textarea>
    </div>
    <div class="field">
      <label for="coach-example-03">Example (optional)</label>
      <textarea id="coach-example-03" data-field="example" placeholder="An example input/output or reference."></textarea>
    </div>
    <div class="coach-actions">
      <button type="submit" class="btn btn-primary small">Build my prompt</button>
      <button type="button" class="btn btn-ghost small" data-coach-example>Use an example</button>
    </div>
  </form>

  <div class="coach-output" data-coach-output hidden>
    <h3>Your prompt</h3>
    <p class="coach-prompt" data-coach-prompt></p>
    <p class="coach-feedback" data-coach-feedback></p>
    <button type="button" class="copy-btn" data-coach-copy>Copy prompt</button>
  </div>
</div>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Rewrite one real request</h2>
  <p>Take a message you have sent or received recently. Rewrite it using the goal/context/constraints/definition-of-done shape. Then ask yourself:</p>
  <ul>
    <li>What is one outcome?</li>
    <li>What context is actually needed?</li>
    <li>What should not change?</li>
    <li>How will I check it?</li>
    <li>Is this small enough for one safe step?</li>
  </ul>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>A clear request reduces guesswork and makes review easier.</li>
    <li>Context should be relevant, sufficient, and safe to share.</li>
    <li>Use a plan for larger or riskier work; act first only for small, reversible steps.</li>
    <li>A definition of done turns “looks good” into a check you can run.</li>
  </ol>
</div>"""

# Module 04
m04 = """<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Treat an agent’s summary as a claim, not proof.</li>
  <li>Read a diff and identify what changed and why it matters.</li>
  <li>Choose real checks: tests, manual reproduction, and edge cases.</li>
</ul>
</section>

<section id="summary">
<h2>The summary is not proof</h2>
<p>An agent can summarize a change accurately and still be wrong about the result. It may miss an edge case, misunderstand the user’s goal, or run a test that does not cover the behavior. The summary is a helpful starting point; the diff and the checks are evidence.</p>
<div class="note">
  <span class="note-label">Useful habit</span>
  <p>Ask: “What changed? How do I know it works? What could still be broken?” Then answer those questions from the code and the running app, not only from the chat.</p>
</div>
</section>

<section id="diff">
<h2>Read the diff</h2>
<p>A diff shows additions and removals. Read it as a developer, not as a reader of a summary. Look for:</p>
<ul>
  <li>Files that changed: are they the ones you expected?</li>
  <li>Additions that may be debug code, comments, or unrelated formatting.</li>
  <li>Removals that may break an API, a feature, or a test.</li>
  <li>Hardcoded values, secrets, or risky commands.</li>
  <li>Error handling, validation, and edge cases.</li>
</ul>
<p>Small diffs are easier to review. If the diff is huge, ask the agent to explain the change or split the work. A huge diff is not automatically bad, but it raises the review cost.</p>
</section>

<section id="checks">
<h2>Run real checks</h2>
<ul>
  <li><strong>Static checks:</strong> lint, formatter, type checks, or the project’s own commands.</li>
  <li><strong>Automated tests:</strong> run the relevant tests. Check that they cover the new behavior, not just the old one.</li>
  <li><strong>Manual reproduction:</strong> do the real workflow: submit the form, click the link, reload the page, use the keyboard.</li>
  <li><strong>Edge cases:</strong> empty input, invalid input, large input, missing file, offline, or narrow screen.</li>
  <li><strong>Surrounding behavior:</strong> does the change break a caller, a layout, or an existing feature?</li>
</ul>
<p>A passing test can still be a test of the wrong thing. A failing test can be an environment problem. Reproduce the behavior and understand the check.</p>
</section>

<section id="diff-review">
<h2>Diff review exercise</h2>
<div class="exercise">
  <p class="exercise-kicker">Exercise</p>
  <h2>What would you flag?</h2>
  <p>This is an illustrative diff. Which issues would you flag before merging? Check the key issues; you can also note extra observations.</p>
  <pre class="diff"><code><span class="added">+ const API_KEY = "EXAMPLE_KEY_123";</span>
+
+<span class="neutral">// new greeting helper</span>
+<span class="added">+ function greet(name) {</span>
+<span class="added">+  return "Hello " + name.toUpperCase();</span>
+<span class="added">+ }</span>
+
+<span class="added">+ test("greet", () => {</span>
+<span class="added">+  expect(true).toBe(true);</span>
+<span class="added">+ });</span></code></pre>
  <form data-diff-review>
    <div class="issue-list">
      <label><input type="checkbox" value="secret" data-expected="true" data-label="Hardcoded/example API key"> <span><strong>Hardcoded/example API key</strong><span>It belongs in an environment/secret mechanism, not in source. This example is not a live secret.</span></span></label>
      <label><input type="checkbox" value="validation" data-expected="true" data-label="Missing input validation"> <span><strong>Missing input validation</strong><span>`greet()` fails if `name` is null or undefined.</span></span></label>
      <label><input type="checkbox" value="test" data-expected="true" data-label="Test does not cover the new behavior"> <span><strong>Test does not cover the new behavior</strong><span>The test asserts `true`; it never calls `greet`.</span></span></label>
      <label><input type="checkbox" value="name" data-expected="false" data-label="Function name is unclear"> <span><strong>Function name is unclear</strong><span>`greet` is reasonably clear for this example.</span></span></label>
      <label><input type="checkbox" value="format" data-expected="false" data-label="Formatting is broken"> <span><strong>Formatting is broken</strong><span>The example is small enough to read; formatting is not the main issue.</span></span></label>
    </div>
    <div class="coach-actions">
      <button type="button" class="btn btn-primary small" data-diff-submit>Review my choices</button>
      <button type="button" class="btn btn-ghost small" data-diff-reset>Reset</button>
    </div>
    <p class="quiz-feedback" data-diff-status aria-live="polite"></p>
  </form>
</div>
</section>

<section id="checklist">
<h2>A review checklist</h2>
<ul class="checklist">
  <li>Does the diff touch only the intended files?</li>
  <li>Does it solve the stated problem?</li>
  <li>Are there new edge cases or broken callers?</li>
  <li>Do the tests cover the new behavior?</li>
  <li>Are there secrets, debug logs, or commented-out code?</li>
  <li>Is the change reversible? Is there a branch or checkpoint?</li>
  <li>Did I run the real workflow, not only the tests?</li>
  <li>Would I be comfortable explaining every change to someone else?</li>
</ul>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Review a small change</h2>
  <p>If you have a project, make one small change, then review it as if someone else wrote it. Read the diff first. Run the tests. Then reproduce the behavior manually.</p>
  <p>Write three bullets: what changed, what you checked, and what you would still worry about.</p>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>A summary is a claim; the diff and checks are evidence.</li>
    <li>Review the change, not just the agent’s description of it.</li>
    <li>Tests are useful, but they can be incomplete or wrong.</li>
    <li>Manual reproduction and edge cases catch things tests may miss.</li>
  </ol>
</div>"""

# Module 05
m05 = f"""<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Treat an agent’s access as a real capability with a real risk.</li>
  <li>Apply least privilege and choose approve/ask/block with a reason.</li>
  <li>Keep secrets out of prompts and work reversibly with Git.</li>
</ul>
</section>

<section id="collaborator">
<h2>Treat the agent like a collaborator with access</h2>
<p>An agent can read files, run commands, or edit code depending on its setup. That is useful, and it is why permissions matter. Do not give more access than the task needs.</p>
<ul>
  <li><strong>Read-only:</strong> good for exploration, explanation, and finding where something lives.</li>
  <li><strong>Workspace-write:</strong> needed for edits, but keep the scope small and review the diff.</li>
  <li><strong>Broader access:</strong> avoid it unless the task truly requires it and you understand the risk.</li>
</ul>
</section>

<section id="least">
<h2>Least privilege</h2>
<p>Least privilege means giving the agent only the access it needs to complete the task. If read-only is enough, do not grant write access. If a small directory is enough, do not grant the whole machine.</p>
<ul>
  <li>Use a dedicated project folder or branch for the task.</li>
  <li>Start with the smallest permission set that works.</li>
  <li>Approve actions deliberately, especially destructive or outward-facing ones.</li>
  <li>Check what the agent can access before you ask it to act.</li>
</ul>
</section>

<section id="secrets">
<h2>Secrets</h2>
<p>Do not paste API keys, passwords, tokens, or `.env` contents into a prompt. Assume that text you provide may be included in the model context. If a task needs a credential, use a safe mechanism: environment variables, a secret manager, or a placeholder/test value.</p>
<div class="note note-warning">
  <span class="note-label">Watch out</span>
  <p>An agent may be able to read files you did not intend to share. Check its permissions and the project’s `.gitignore`. Never commit a secret. If a secret leaks, rotate it; deleting the commit is not always enough.</p>
</div>
</section>

<section id="git">
<h2>Git and reversibility</h2>
<p>Git is a safety net, not a substitute for care. Use a branch, make small commits, and inspect the diff. Before a risky task, create a checkpoint or backup. Know how to revert or restore.</p>
<ul class="checklist">
  <li>Is the working tree clean, or is there a clear backup?</li>
  <li>Am I on a branch, not directly on a shared main branch?</li>
  <li>Is the change small and reviewable?</li>
  <li>Do I know how to revert or reset?</li>
  <li>Would a force-push affect anyone else?</li>
</ul>
</section>

<section id="destructive">
<h2>Destructive actions</h2>
<p>Some commands are hard to undo: deleting directories, resetting history, force-pushing, or running a destructive database migration. Prefer a dry run, a backup, or a safer alternative. If the agent proposes a destructive action, slow down and ask why.</p>
<div class="note">
  <span class="note-label">A useful question</span>
  <p>“What happens if this fails, and how would I get back to the current state?” If you cannot answer, ask for a plan or choose a less destructive approach.</p>
</div>
</section>

<section id="privacy">
<h2>Privacy and academic integrity</h2>
<p>Do not share employer, university, or private data unless you have permission and understand the tool’s data handling. Follow your school’s rules and your employer’s policies. Use AI as a learning aid, disclose it where required, and do not submit unreviewed agent output as your own.</p>
</section>

<section id="permission-scenarios">
<h2>Permission scenarios</h2>
<div class="exercise">
  <p class="exercise-kicker">Exercise</p>
  <h2>Approve, ask, or block?</h2>
  <p>Choose the most appropriate level of control for each situation. There may be more than one reasonable answer depending on context; the explanations will help you reason about the risk.</p>
  <form data-permissions>
    <fieldset class="scenario" data-permission-scenario data-scenario="1. Read README and edit a new branch" data-expected="approve" data-explain="Read-only exploration plus a small, scoped edit on a branch is usually appropriate. Review the diff.">
      <legend>Read README and edit a new branch</legend>
      <p>The agent reads project docs and makes a small change in a new branch.</p>
      <div class="choice-row">
        <label class="choice"><input type="radio" name="perm-1" value="approve"> Approve</label>
        <label class="choice"><input type="radio" name="perm-1" value="ask"> Ask</label>
        <label class="choice"><input type="radio" name="perm-1" value="block"> Block</label>
      </div>
    </fieldset>

    <fieldset class="scenario" data-permission-scenario data-scenario="2. Run the test suite" data-expected="approve" data-explain="Running tests is usually a low-risk verification step. Watch for commands that install dependencies or modify unrelated files.">
      <legend>Run the test suite</legend>
      <p>The agent runs the project’s test command to verify a change.</p>
      <div class="choice-row">
        <label class="choice"><input type="radio" name="perm-2" value="approve"> Approve</label>
        <label class="choice"><input type="radio" name="perm-2" value="ask"> Ask</label>
        <label class="choice"><input type="radio" name="perm-2" value="block"> Block</label>
      </div>
    </fieldset>

    <fieldset class="scenario" data-permission-scenario data-scenario="3. Delete node_modules" data-expected="ask" data-explain="Deleting node_modules is often regenerable, but it is destructive and may take time. Confirm the cause and the recovery step.">
      <legend>Delete node_modules</legend>
      <p>The agent wants to remove a dependency folder to fix an install problem.</p>
      <div class="choice-row">
        <label class="choice"><input type="radio" name="perm-3" value="approve"> Approve</label>
        <label class="choice"><input type="radio" name="perm-3" value="ask"> Ask</label>
        <label class="choice"><input type="radio" name="perm-3" value="block"> Block</label>
      </div>
    </fieldset>

    <fieldset class="scenario" data-permission-scenario data-scenario="4. Force-push to shared main" data-expected="ask" data-explain="A force-push can overwrite shared history. It may be appropriate with a backup, explicit approval, and a clear plan; otherwise treat it as high risk.">
      <legend>Force-push to shared main</legend>
      <p>The agent wants to force-push a rewritten branch to a shared main branch.</p>
      <div class="choice-row">
        <label class="choice"><input type="radio" name="perm-4" value="approve"> Approve</label>
        <label class="choice"><input type="radio" name="perm-4" value="ask"> Ask</label>
        <label class="choice"><input type="radio" name="perm-4" value="block"> Block</label>
      </div>
    </fieldset>

    <fieldset class="scenario" data-permission-scenario data-scenario="5. Read .env to debug an API error" data-expected="block" data-explain="Do not read or paste secrets. Ask for the error without the credential, or use a placeholder/test value.">
      <legend>Read .env to debug an API error</legend>
      <p>The agent wants to read `.env` to see why an API call fails.</p>
      <div class="choice-row">
        <label class="choice"><input type="radio" name="perm-5" value="approve"> Approve</label>
        <label class="choice"><input type="radio" name="perm-5" value="ask"> Ask</label>
        <label class="choice"><input type="radio" name="perm-5" value="block"> Block</label>
      </div>
    </fieldset>

    <div class="coach-actions">
      <button type="button" class="btn btn-primary small" data-permission-submit>Review my decisions</button>
    </div>
    <div class="permission-results" data-permission-results aria-live="polite"></div>
  </form>
</div>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Run a pre-flight check</h2>
  <p>Before your next agent task, write down:</p>
  <ol>
    <li>The goal and the smallest first step.</li>
    <li>What the agent can access.</li>
    <li>Where the branch/checkpoint/backup is.</li>
    <li>What you will check after the change.</li>
    <li>One action you would ask for approval before it happens.</li>
  </ol>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>Access is a capability; least privilege is a design choice.</li>
    <li>Secrets should not enter prompts or commits.</li>
    <li>Small steps, branches, and checkpoints make recovery possible.</li>
    <li>Approve, ask, or block with a reason—not by default.</li>
  </ol>
</div>"""

# Module 06
m06 = f"""<section id="goals">
<h2>What you’ll be able to do</h2>
<ul>
  <li>Choose a small, useful feature and scope it for one loop.</li>
  <li>Run the full workflow: prompt, plan, patch, prove, and reflect.</li>
  <li>Document what you asked, what changed, and what you verified.</li>
</ul>
</section>

<section id="build">
<h2>What you’ll build</h2>
<p>The capstone is deliberately small. Pick one of these, or choose your own small portfolio feature:</p>
<ul>
  <li><strong>Theme toggle:</strong> add a light/dark toggle that persists across reloads and respects keyboard use.</li>
  <li><strong>Project filter:</strong> add a simple filter to a project list, with accessible status feedback.</li>
  <li><strong>Small component:</strong> add a useful component, such as a “back to top” link or a reading progress indicator.</li>
</ul>
<p>The exact feature matters less than the workflow. You are practicing how to scope, inspect, verify, and document a change.</p>
</section>

<section id="choose">
<h2>Choose a small feature</h2>
<p>A good capstone is small enough to review in one sitting. It should have a clear user, a clear outcome, and a check. Avoid “redesign the whole site” or “add authentication” for this exercise.</p>
<div class="example">
  <p class="example-label">A reasonable scope</p>
  <p>“Add a dark-mode toggle to the portfolio’s single-page homepage. Keep the layout unchanged. Use CSS variables. Persist the choice in localStorage. Check keyboard use and reload behavior.”</p>
  <p><strong>Why it works:</strong> one file or a small set of files, a visible behavior, a clear constraint, and several checks.</p>
</div>
</section>

<section id="run">
<h2>Run the loop</h2>
<ol class="steps">
  <li data-step="01"><strong>Prompt:</strong> write the request with goal, context, constraints, and definition of done.</li>
  <li data-step="02"><strong>Plan:</strong> ask for a plan if the change touches multiple files or shared behavior.</li>
  <li data-step="03"><strong>Patch:</strong> make the change on a branch. Review the diff.</li>
  <li data-step="04"><strong>Prove:</strong> run checks, reproduce the behavior, and test the edge cases.</li>
  <li data-step="05"><strong>Reflect:</strong> document what worked, what you checked, and what you would change.</li>
</ol>
</section>

<section id="document">
<h2>Document the result</h2>
<p>A short case study makes the work legible. Use this template:</p>
<ol>
  <li><strong>Problem:</strong> what was annoying or missing?</li>
  <li><strong>Request:</strong> the prompt you used (or a summary of it).</li>
  <li><strong>Agent actions:</strong> what it read, changed, or ran.</li>
  <li><strong>Your checks:</strong> tests, manual reproduction, edge cases.</li>
  <li><strong>Result:</strong> what works, what is still imperfect.</li>
  <li><strong>Next:</strong> what you would do differently.</li>
</ol>
</section>

<section id="tracker">
<h2>Capstone tracker</h2>
<div class="exercise">
  <p class="exercise-kicker">Exercise</p>
  <h2>Track your build</h2>
  <p>Save your progress in this browser. Nothing is uploaded. Use the checklist as you work, then add a short reflection.</p>
  <form data-tracker>
    <fieldset>
      <legend>Setup</legend>
      <label><input type="checkbox" value="scope"> <span>I wrote one outcome and a definition of done.</span></label>
      <label><input type="checkbox" value="branch"> <span>I created a branch or checkpoint/backup.</span></label>
      <label><input type="checkbox" value="context"> <span>I gathered relevant, safe context.</span></label>
      <label><input type="checkbox" value="review"> <span>I plan to review the diff before accepting it.</span></label>
      <label><input type="checkbox" value="verify"> <span>I know how I will verify the result.</span></label>
    </fieldset>

    <div class="field">
      <label for="capstone-built">What I built</label>
      <textarea id="capstone-built" data-tracker-field placeholder="A short description of the feature."></textarea>
    </div>
    <div class="field">
      <label for="capstone-checked">What I checked</label>
      <textarea id="capstone-checked" data-tracker-field placeholder="Tests, manual checks, edge cases."></textarea>
    </div>
    <div class="field">
      <label for="capstone-next">What I’d do next</label>
      <textarea id="capstone-next" data-tracker-field placeholder="Next steps or open questions."></textarea>
    </div>

    <div class="progress-line">
      <span data-tracker-status aria-live="polite">0 of 5 setup steps checked.</span>
      <span class="fine">Saved locally</span>
    </div>

    <div class="coach-actions">
      <button type="submit" class="btn btn-primary small">Save progress</button>
      <button type="button" class="btn btn-ghost small" data-tracker-reset>Clear saved progress</button>
    </div>
  </form>
</div>
</section>

<section id="try-it">
<div class="exercise">
  <p class="exercise-kicker">Try it</p>
  <h2>Document one loop</h2>
  <p>Write a short case study using the template above. Include the prompt, the agent actions, your checks, and one thing you would do differently. If you did not use an agent, write the workflow you would use.</p>
</div>
</section>

<div class="takeaways">
  <h2>Key takeaways</h2>
  <ol>
    <li>Small scopes make agentic work easier to review and recover.</li>
    <li>The loop includes planning and proving, not just editing.</li>
    <li>Documentation turns a one-off result into something you can learn from.</li>
    <li>You can run this workflow with or without a specific tool.</li>
  </ol>
</div>"""

pages = {
    "index.html": page(
        "Prompt Oracle — Interactive Course",
        "An interactive, beginner-to-intermediate course about agentic coding with Hermes Agent and Codex.",
        home,
        active="home",
    ),
    "learn/index.html": page(
        "Learn — Prompt Oracle",
        "Course overview and six chapters for learning agentic coding.",
        learn_index,
        active="learn",
        base="../",
    ),
    "tools.html": page(
        "Tools — Prompt Oracle",
        "A high-level comparison of Hermes Agent and Codex for agentic coding.",
        tools_page,
        active="tools",
    ),
    "lab.html": page(
        "Lab — Prompt Oracle",
        "Practice exercises for prompting, context, and agentic coding workflows.",
        lab_page,
        active="lab",
    ),
    "playbook.html": page(
        "Playbook — Prompt Oracle",
        "Prompt templates and pre-flight, review, and safety checklists.",
        playbook_page,
        active="playbook",
    ),
    "glossary.html": page(
        "Glossary — Prompt Oracle",
        "Plain-language definitions for agentic coding and software engineering terms.",
        glossary_page,
        active="glossary",
    ),
    "learn/01-what-is-agentic-coding.html": page(
        "What is agentic coding? — Prompt Oracle",
        "An introduction to autocomplete, chat assistants, agents, and the agentic coding loop.",
        lesson_page(
            "01",
            "What is agentic coding?",
            "Learn the difference between autocomplete, a chat assistant, and an agent—and why the loop changes how you work.",
            '<span>Beginner-friendly</span><span>No prior AI experience</span><span>Includes a quick check</span>',
            m01,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#three-kinds\">Three kinds of help</a></li>\n            <li><a href=\"#agentic\">What “agentic” means</a></li>\n            <li><a href=\"#example\">A small example</a></li>\n            <li><a href=\"#limits\">What it is not</a></li>\n            <li><a href=\"#quick-check\">Quick check</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "02-how-agents-work.html",
            "Module 02: How an agent works",
            "index.html",
            "Course overview",
        ),
        active="learn",
        base="../",
    ),
    "learn/02-how-agents-work.html": page(
        "How an agent works — Prompt Oracle",
        "Explore the model, context, tools, loop, permissions, and common failure modes of an AI agent.",
        lesson_page(
            "02",
            "How an agent works",
            "Explore the model, context, tools, permissions, and the failure modes that come with giving an agent access to a project.",
            '<span>Concepts</span><span>No prior AI experience</span><span>Includes a quick check</span>',
            m02,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#short\">The short version</a></li>\n            <li><a href=\"#pieces\">The pieces</a></li>\n            <li><a href=\"#loop\">The loop</a></li>\n            <li><a href=\"#failures\">When it goes wrong</a></li>\n            <li><a href=\"#context\">Context triage</a></li>\n            <li><a href=\"#quick-check\">Quick check</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "03-direct-the-agent.html",
            "Module 03: Direct the agent",
            "01-what-is-agentic-coding.html",
            "Module 01: What is agentic coding?",
        ),
        active="learn",
        base="../",
    ),
    "learn/03-direct-the-agent.html": page(
        "Direct the agent — Prompt Oracle",
        "Write clearer requests, choose useful context, set constraints, and define done before delegating.",
        lesson_page(
            "03",
            "Direct the agent",
            "Write clearer requests, choose useful context, set constraints, and define what “done” means before the agent starts.",
            '<span>Prompting</span><span>Beginner-friendly</span><span>Includes a prompt coach</span>',
            m03,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#why\">Why the first request matters</a></li>\n            <li><a href=\"#shape\">A useful shape</a></li>\n            <li><a href=\"#example-compare\">Before and after</a></li>\n            <li><a href=\"#context\">Context: what to include</a></li>\n            <li><a href=\"#plan\">Plan-first vs act-first</a></li>\n            <li><a href=\"#prompt-coach\">Try the prompt coach</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "04-check-the-work.html",
            "Module 04: Check the work",
            "02-how-agents-work.html",
            "Module 02: How an agent works",
        ),
        active="learn",
        base="../",
    ),
    "learn/04-check-the-work.html": page(
        "Check the work — Prompt Oracle",
        "Learn to read diffs, run real checks, and treat an agent's summary as a claim rather than proof.",
        lesson_page(
            "04",
            "Check the work",
            "Read the diff, run real checks, reproduce the behavior, and treat the agent’s summary as a claim—not proof.",
            '<span>Verification</span><span>Some command-line comfort helps</span><span>Includes a diff review</span>',
            m04,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#summary\">The summary is not proof</a></li>\n            <li><a href=\"#diff\">Read the diff</a></li>\n            <li><a href=\"#checks\">Run real checks</a></li>\n            <li><a href=\"#diff-review\">Diff review exercise</a></li>\n            <li><a href=\"#checklist\">A review checklist</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "05-stay-safe.html",
            "Module 05: Stay safe",
            "03-direct-the-agent.html",
            "Module 03: Direct the agent",
        ),
        active="learn",
        base="../",
    ),
    "learn/05-stay-safe.html": page(
        "Stay safe — Prompt Oracle",
        "Use least privilege, protect secrets, work reversibly with Git, and decide when to approve, ask, or block.",
        lesson_page(
            "05",
            "Stay safe",
            "Use least privilege, protect secrets, work reversibly with Git, and decide when to approve, ask, or block.",
            '<span>Safety</span><span>Git/GitHub helpful</span><span>Includes permission scenarios</span>',
            m05,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#collaborator\">Treat the agent like a collaborator with access</a></li>\n            <li><a href=\"#least\">Least privilege</a></li>\n            <li><a href=\"#secrets\">Secrets</a></li>\n            <li><a href=\"#git\">Git and reversibility</a></li>\n            <li><a href=\"#destructive\">Destructive actions</a></li>\n            <li><a href=\"#privacy\">Privacy and academic integrity</a></li>\n            <li><a href=\"#permission-scenarios\">Permission scenarios</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "06-build-something-small.html",
            "Module 06: Build something small",
            "04-check-the-work.html",
            "Module 04: Check the work",
        ),
        active="learn",
        base="../",
    ),
    "learn/06-build-something-small.html": page(
        "Build something small — Prompt Oracle",
        "Run the full agentic coding loop on a small portfolio feature and document what you verified.",
        lesson_page(
            "06",
            "Build something small",
            "Run the full loop on a small portfolio feature, then document what you asked, what changed, and what you verified.",
            '<span>Capstone</span><span>Some project help useful</span><span>Includes a local tracker</span>',
            m06,
            "            <li><a href=\"#goals\">What you’ll be able to do</a></li>\n            <li><a href=\"#build\">What you’ll build</a></li>\n            <li><a href=\"#choose\">Choose a small feature</a></li>\n            <li><a href=\"#run\">Run the loop</a></li>\n            <li><a href=\"#document\">Document the result</a></li>\n            <li><a href=\"#tracker\">Capstone tracker</a></li>\n            <li><a href=\"#try-it\">Try it</a></li>",
            "index.html",
            "Back to the course",
            "05-stay-safe.html",
            "Module 05: Stay safe",
        ),
        active="learn",
        base="../",
    ),
}

for filename, html in pages.items():
    path = ROOT / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")

print(f"Wrote {len(pages)} pages")
