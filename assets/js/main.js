(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const motionToggle = document.getElementById("motion-toggle");
  const motionKey = "prompt-oracle-motion";

  function setMotion(enabled) {
    document.documentElement.classList.toggle("motion-off", !enabled);
    if (motionToggle) {
      motionToggle.hidden = false;
      motionToggle.setAttribute("aria-pressed", String(enabled));
      motionToggle.setAttribute("aria-label", enabled ? "Motion on" : "Motion off");
      const label = motionToggle.querySelector(".motion-label");
      if (label) label.textContent = enabled ? "Motion on" : "Motion off";
    }
    try {
      localStorage.setItem(motionKey, enabled ? "on" : "off");
    } catch (error) {
      // Storage can be unavailable in private mode; the toggle still works for the session.
    }
  }

  if (motionToggle) {
    let motionOn = !reduceMotion;
    try {
      motionOn = localStorage.getItem(motionKey) !== "off";
    } catch (error) {
      motionOn = !reduceMotion;
    }
    if (reduceMotion) motionOn = false;
    setMotion(motionOn);
    if (reduceMotion) motionToggle.disabled = true;
    motionToggle.addEventListener("click", () => {
      setMotion(motionToggle.getAttribute("aria-pressed") !== "true");
    });
  }

  async function copyText(text) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch (error) {
      // Fall through to the older clipboard method.
    }

    try {
      const area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.focus();
      area.select();
      const ok = document.execCommand("copy");
      document.body.removeChild(area);
      return ok;
    } catch (error) {
      return false;
    }
  }

  document.querySelectorAll("[data-copy-target]").forEach((button) => {
    button.addEventListener("click", async () => {
      const target = document.querySelector(button.dataset.copyTarget);
      if (!target) return;

      const text = target.tagName === "TEXTAREA" ? target.value : target.innerText;
      const ok = await copyText(text);
      const original = button.textContent;
      button.textContent = ok ? "Copied" : "Copy failed";
      window.setTimeout(() => {
        button.textContent = original;
      }, 2200);
    });
  });

  document.querySelectorAll("[data-quiz]").forEach((quiz) => {
    const buttons = Array.from(quiz.querySelectorAll("[data-answer]"));
    const feedback = quiz.querySelector("[data-quiz-feedback]");
    const reset = quiz.querySelector("[data-quiz-reset]");
    const correctText = quiz.dataset.correctFeedback || "That’s correct.";
    const incorrectText = quiz.dataset.incorrectFeedback || "Not quite. Review the hint and try again.";

    function resetQuiz() {
      buttons.forEach((button) => {
        button.disabled = false;
      });
      if (feedback) {
        feedback.textContent = "";
        feedback.className = "quiz-feedback";
      }
    }

    buttons.forEach((button) => {
      button.addEventListener("click", () => {
        const correct = button.dataset.answer === "correct";
        if (feedback) {
          feedback.textContent = correct ? correctText : incorrectText;
          feedback.className = "quiz-feedback " + (correct ? "is-correct" : "is-incorrect");
        }
        buttons.forEach((item) => {
          item.disabled = true;
        });
      });
    });

    if (reset) {
      reset.addEventListener("click", resetQuiz);
    }
  });

  const loopRoot = document.querySelector("[data-loop]");
  if (loopRoot) {
    const steps = [
      {
        kicker: "Step 1 of 4",
        title: "Prompt",
        input: "One outcome: add a dark-mode toggle to the study page. Context: static HTML, CSS, and JS. Constraint: keep the layout. Success: the toggle changes colors and survives a reload.",
        action: "Reads the request and the relevant files; finds where theme colors and the toggle belong.",
        check: "Is the goal one outcome? Is the context enough? Is the success criterion testable?"
      },
      {
        kicker: "Step 2 of 4",
        title: "Plan",
        input: "The request plus a note: “Use CSS variables. No new dependencies. Don’t change the content.”",
        action: "Proposes a small plan: add a toggle button, switch color tokens, add a tiny script, and choose where to store the preference.",
        check: "Does the plan match the scope? What permissions will it need? Which files are at risk?"
      },
      {
        kicker: "Step 3 of 4",
        title: "Patch",
        input: "Approval to edit the study page; the rest of the project stays read-only.",
        action: "Edits the HTML, CSS, and JS and runs a local check. The diff is small and reviewable.",
        check: "Read the diff. Does it touch only the requested files? Any hardcoded colors or secrets? Any destructive commands?"
      },
      {
        kicker: "Step 4 of 4",
        title: "Prove",
        input: "The updated page and a simple check: toggle the theme, reload, and inspect the colors.",
        action: "Runs the check. It fails: the toggle works in light mode but not dark mode. The agent reports the failure and the file it changed.",
        check: "Reproduce the failure yourself. Is the test real? Does a fix address the cause? Then iterate back to Patch."
      }
    ];

    const stepButtons = Array.from(loopRoot.querySelectorAll("[data-loop-step]"));
    const stageKicker = loopRoot.querySelector("[data-stage-kicker]");
    const stageTitle = loopRoot.querySelector("[data-stage-title]");
    const stageInput = loopRoot.querySelector("[data-stage-input]");
    const stageAction = loopRoot.querySelector("[data-stage-action]");
    const stageCheck = loopRoot.querySelector("[data-stage-check]");
    const iterationNote = loopRoot.querySelector("[data-iteration-note]");
    const prevBtn = loopRoot.querySelector("[data-loop-prev]");
    const nextBtn = loopRoot.querySelector("[data-loop-next]");
    const playBtn = loopRoot.querySelector("[data-loop-play]");

    let current = 0;
    let iterated = false;
    let playTimer = null;
    let playing = false;

    function renderLoop() {
      const step = steps[current];
      if (stageKicker) stageKicker.textContent = step.kicker;
      if (stageTitle) stageTitle.textContent = step.title;
      if (stageInput) stageInput.textContent = step.input;
      if (stageAction) stageAction.textContent = step.action;
      if (stageCheck) stageCheck.textContent = step.check;

      stepButtons.forEach((button, index) => {
        const active = index === current;
        button.classList.toggle("is-active", active);
        button.setAttribute("aria-pressed", String(active));
      });

      if (current === 3 && iterationNote) {
        iterationNote.hidden = false;
        iterationNote.textContent = "Illustrative result: the dark-mode check fails. The loop is not finished—it returns to Patch with this failure as context.";
      } else if (iterationNote) {
        iterationNote.hidden = true;
        iterationNote.textContent = "";
      }

      if (nextBtn) nextBtn.textContent = current === 3 ? "Back to Patch" : "Next step";
      if (prevBtn) prevBtn.disabled = current === 0 && !iterated;
    }

    function stopLoop() {
      if (playTimer !== null) {
        window.clearInterval(playTimer);
        playTimer = null;
      }
      playing = false;
      if (playBtn) playBtn.textContent = "Play loop";
    }

    function nextStep() {
      if (current === 3) {
        current = 2;
        iterated = true;
        renderLoop();
        if (iterationNote) {
          iterationNote.hidden = false;
          iterationNote.textContent = "Iteration: the loop returns to Patch with the failing check. This time, fix the cause—not just the symptom.";
        }
        if (nextBtn) nextBtn.textContent = "Next step";
        return;
      }

      current = Math.min(3, current + 1);
      renderLoop();
    }

    function prevStep() {
      current = Math.max(0, current - 1);
      renderLoop();
    }

    stepButtons.forEach((button) => {
      button.addEventListener("click", () => {
        stopLoop();
        current = Number(button.dataset.loopStep);
        renderLoop();
      });
    });

    if (nextBtn) {
      nextBtn.addEventListener("click", () => {
        stopLoop();
        nextStep();
      });
    }

    if (prevBtn) {
      prevBtn.addEventListener("click", () => {
        stopLoop();
        prevStep();
      });
    }

    if (playBtn) {
      playBtn.addEventListener("click", () => {
        if (playing) {
          stopLoop();
          return;
        }

        stopLoop();
        playing = true;
        playBtn.textContent = "Pause";
        current = 0;
        renderLoop();

        playTimer = window.setInterval(() => {
          if (current < 3) {
            current += 1;
            renderLoop();
          } else {
            stopLoop();
          }
        }, 1500);
      });
    }

    renderLoop();
  }

  document.querySelectorAll("[data-prompt-coach]").forEach((root) => {
    const form = root.querySelector("[data-coach-form]");
    if (!form) return;

    const output = root.querySelector("[data-coach-output]");
    const promptEl = root.querySelector("[data-coach-prompt]");
    const feedback = root.querySelector("[data-coach-feedback]");
    const example = root.querySelector("[data-coach-example]");
    const copy = root.querySelector("[data-coach-copy]");

    const fields = {
      goal: root.querySelector('[data-field="goal"]'),
      context: root.querySelector('[data-field="context"]'),
      constraints: root.querySelector('[data-field="constraints"]'),
      success: root.querySelector('[data-field="success"]'),
      example: root.querySelector('[data-field="example"]')
    };

    function buildPrompt(values) {
      return [
        "Coding task help",
        "",
        `Goal: ${values.goal || "Add a clear, specific goal."}`,
        `Context: ${values.context || "Add the relevant files, error message, or project details."}`,
        `Constraints: ${values.constraints || "Add constraints: scope, style, dependencies, and files to avoid."}`,
        `Definition of done: ${values.success || "Add a testable success criterion."}`,
        `Example: ${values.example || "Optional: add an example input/output or a reference."}`
      ].join("\n");
    }

    function missingFields(values) {
      return Object.entries(values)
        .filter(([key, value]) => key !== "example" && !value.trim())
        .map(([key]) => key);
    }

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const values = {
        goal: (fields.goal?.value || "").trim(),
        context: (fields.context?.value || "").trim(),
        constraints: (fields.constraints?.value || "").trim(),
        success: (fields.success?.value || "").trim(),
        example: (fields.example?.value || "").trim()
      };

      if (!values.goal) {
        if (feedback) {
          feedback.textContent = "Add a goal first. A good goal names one outcome you want.";
          feedback.className = "coach-feedback is-incorrect";
        }
        if (output) output.hidden = true;
        return;
      }

      const missing = missingFields(values);
      if (promptEl) promptEl.textContent = buildPrompt(values);
      if (output) output.hidden = false;

      if (feedback) {
        if (missing.length === 0) {
          feedback.textContent = "This prompt has the core pieces. Before you send it, check that the scope is small and the success criterion is testable.";
          feedback.className = "coach-feedback";
        } else {
          const labels = {
            context: "context",
            constraints: "constraints",
            success: "a definition of done"
          };
          const missingText = missing.map((key) => labels[key] || key).join(", ");
          feedback.textContent = `Add the missing pieces before sending: ${missingText}. This is practice feedback, not an AI judge.`;
          feedback.className = "coach-feedback is-incorrect";
        }
      }
    });

    if (example) {
      example.addEventListener("click", () => {
        if (fields.goal) fields.goal.value = "Add a dark-mode toggle to the static study page";
        if (fields.context) fields.context.value = "The page is a single index.html with inline CSS and a small script. The layout should not shift.";
        if (fields.constraints) fields.constraints.value = "Use CSS variables, no new dependencies, and keep the content unchanged.";
        if (fields.success) fields.success.value = "The toggle switches colors, persists after reload, and works with keyboard only.";
        if (fields.example) fields.example.value = "Light mode: warm paper background, dark text. Dark mode: deep green-black background, warm off-white text.";
        form.requestSubmit();
      });
    }

    if (copy && promptEl) {
      copy.addEventListener("click", async () => {
        const ok = await copyText(promptEl.textContent);
        copy.textContent = ok ? "Copied" : "Copy failed";
        window.setTimeout(() => {
          copy.textContent = "Copy prompt";
        }, 2200);
      });
    }
  });

  document.querySelectorAll("[data-diff-review]").forEach((form) => {
    const submit = form.querySelector("[data-diff-submit]");
    const reset = form.querySelector("[data-diff-reset]");
    const status = form.querySelector("[data-diff-status]");
    if (!submit || !status) return;

    const expected = Array.from(form.querySelectorAll('input[data-expected="true"]'));
    const labels = Object.fromEntries(expected.map((box) => [box.value, box.dataset.label || box.value]));

    submit.addEventListener("click", () => {
      const selected = Array.from(form.querySelectorAll('input[type="checkbox"]:checked')).map((box) => box.value);
      const missing = expected.filter((box) => !selected.includes(box.value));

      if (missing.length === 0) {
        status.textContent = "Good catch. You flagged the key issues in this diff. A real review also checks behavior, edge cases, accessibility, and the surrounding code.";
        status.className = "quiz-feedback is-correct";
      } else {
        status.textContent = `Not yet. You still need to flag: ${missing.map((value) => labels[value] || value).join("; ")}.`;
        status.className = "quiz-feedback is-incorrect";
      }
    });

    if (reset) {
      reset.addEventListener("click", () => {
        form.querySelectorAll('input[type="checkbox"]').forEach((box) => {
          box.checked = false;
        });
        status.textContent = "";
        status.className = "quiz-feedback";
      });
    }
  });

  document.querySelectorAll("[data-permissions]").forEach((form) => {
    const submit = form.querySelector("[data-permission-submit]");
    const results = form.querySelector("[data-permission-results]");
    if (!submit || !results) return;

    const scenarios = Array.from(form.querySelectorAll("[data-permission-scenario]"));

    submit.addEventListener("click", () => {
      const messages = [];
      let allCorrect = true;

      scenarios.forEach((scenario) => {
        const selected = scenario.querySelector('input[type="radio"]:checked');
        const expected = scenario.dataset.expected;
        const name = scenario.dataset.scenario || "Scenario";

        if (selected && selected.value === expected) {
          messages.push(`${name}: correct.`);
        } else {
          allCorrect = false;
          messages.push(`${name}: review the recommended answer. ${scenario.dataset.explain || ""}`.trim());
        }
      });

      results.textContent = messages.join(" ");
      results.className = "permission-results " + (allCorrect ? "is-correct" : "is-incorrect");
    });
  });

  document.querySelectorAll("[data-tracker]").forEach((form) => {
    const checkboxes = Array.from(form.querySelectorAll('input[type="checkbox"]'));
    const notes = Array.from(form.querySelectorAll("[data-tracker-field]"));
    const status = form.querySelector("[data-tracker-status]");
    const reset = form.querySelector("[data-tracker-reset]");
    const key = "acl-capstone-v1";
    let storageAvailable = true;

    function updateStatus() {
      if (!status) return;
      const count = checkboxes.filter((box) => box.checked).length;
      const storageNote = storageAvailable ? "Notes save in this browser only." : "Local storage is unavailable; progress won’t persist.";
      status.textContent = `${count} of ${checkboxes.length} setup steps checked. ${storageNote}`;
    }

    function save() {
      if (!storageAvailable) return;
      try {
        const data = {
          checked: checkboxes.map((box) => box.checked),
          notes: notes.map((note) => note.value),
          savedAt: new Date().toISOString()
        };
        window.localStorage.setItem(key, JSON.stringify(data));
        updateStatus();
      } catch (error) {
        storageAvailable = false;
        updateStatus();
      }
    }

    function load() {
      try {
        const raw = window.localStorage.getItem(key);
        if (!raw) return;
        const data = JSON.parse(raw);
        checkboxes.forEach((box, index) => {
          box.checked = Boolean(data.checked?.[index]);
        });
        notes.forEach((note, index) => {
          note.value = data.notes?.[index] || "";
        });
        updateStatus();
      } catch (error) {
        storageAvailable = false;
        updateStatus();
      }
    }

    form.addEventListener("input", save);
    form.addEventListener("change", save);
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      save();
      if (status) status.textContent = "Progress saved in this browser.";
    });

    if (reset) {
      reset.addEventListener("click", () => {
        if (!window.confirm("Clear saved progress in this browser?")) return;
        try {
          window.localStorage.removeItem(key);
        } catch (error) {
          storageAvailable = false;
        }
        form.reset();
        updateStatus();
      });
    }

    load();
  });

  document.querySelectorAll("[data-context-triage]").forEach((form) => {
    const submit = form.querySelector("[data-context-submit]");
    const reset = form.querySelector("[data-context-reset]");
    const status = form.querySelector("[data-context-status]");
    if (!submit || !status) return;

    const required = new Set(["readme", "source", "error"]);
    const avoid = new Set(["full-repo", "env", "personal-notes"]);

    submit.addEventListener("click", () => {
      const selected = new Set(Array.from(form.querySelectorAll('input[type="checkbox"]:checked')).map((box) => box.value));
      const missing = Array.from(required).filter((value) => !selected.has(value));
      const includedAvoid = Array.from(avoid).filter((value) => selected.has(value));

      if (missing.length === 0 && includedAvoid.length === 0) {
        status.textContent = "Good context. Include the README, the relevant source file, and the actual error; leave out the full repo dump, secrets, and unrelated personal notes.";
        status.className = "quiz-feedback is-correct";
      } else {
        const parts = [];
        if (missing.length > 0) parts.push(`still include: ${missing.join(", ")}`);
        if (includedAvoid.length > 0) parts.push(`leave out: ${includedAvoid.join(", ")}`);
        status.textContent = `Not quite. Your context ${parts.join(" and ")}.`;
        status.className = "quiz-feedback is-incorrect";
      }
    });

    if (reset) {
      reset.addEventListener("click", () => {
        form.querySelectorAll('input[type="checkbox"]').forEach((box) => {
          box.checked = false;
        });
        status.textContent = "";
        status.className = "quiz-feedback";
      });
    }
  });

  const glossaryFilter = document.querySelector("[data-glossary-filter]");
  if (glossaryFilter) {
    const terms = Array.from(document.querySelectorAll("[data-term]"));
    glossaryFilter.addEventListener("input", () => {
      const query = glossaryFilter.value.trim().toLowerCase();
      terms.forEach((term) => {
        term.hidden = Boolean(query) && !term.textContent.toLowerCase().includes(query);
      });
    });
  }

  const printButton = document.querySelector("[data-print]");
  if (printButton) {
    printButton.addEventListener("click", () => window.print());
  }

  const statusText = document.getElementById("status-text");
  if (statusText && !reduceMotion) {
    const statuses = ["System online", "Loop ready", "Human approval ready", "Local only"];
    let statusIndex = 0;
    window.setInterval(() => {
      statusIndex = (statusIndex + 1) % statuses.length;
      statusText.textContent = statuses[statusIndex];
    }, 3600);
  }

  const glitchTargets = Array.from(document.querySelectorAll(".glitch"));
  if (glitchTargets.length && !reduceMotion) {
    const glitchTimers = new WeakMap();

    function triggerGlitch(element) {
      element.classList.remove("is-glitching");
      void element.offsetWidth;
      element.classList.add("is-glitching");
      window.clearTimeout(glitchTimers.get(element));
      glitchTimers.set(
        element,
        window.setTimeout(
          () => element.classList.remove("is-glitching"),
          220 + Math.random() * 300
        )
      );
    }

    window.setInterval(() => {
      glitchTargets.forEach((element) => {
        if (Math.random() < 0.6) triggerGlitch(element);
      });
    }, 2600);
  }
})();
