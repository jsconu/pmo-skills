# AI Skills for Project Managers, Team Leads and Anyone Who Owns a Deadline

[![PMO Skills filtered downloads](https://raw.githubusercontent.com/jsconu/Ondatrace-Overview/master/ai-skills/pmo-downloads.svg)](https://github.com/jsconu/Ondatrace-Overview#ai-skill-downloads "GitHub file downloads with likely bulk tests excluded")

[![Skills CLI — Install](https://img.shields.io/badge/Skills_CLI-Install-0d9488)](#step-1-install-the-skills)

## [Download all PMO skills as one Claude upload (ZIP)](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills.zip)

Upload it once and Claude picks the right skill for whatever you ask. Prefer separate skills? [Download the bundle of individual skill ZIPs](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.zip). For ChatGPT and other assistants, [download all skills as one Markdown file](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.md).

PMO Skills is for individual use in the AI you already use. [Ondatrace Delivery Agents](https://github.com/jsconu/ondatrace-delivery-agents) gives colleagues a shared place to check deadlines and risks across tools and follow up on decisions.

**Find these useful?** Star the repository to follow its development, or [contribute a reproducible example or feedback](#contributing). Want to help build them? [Become a collaborator](#become-a-collaborator).

Agent skills for project managers, sponsors and PMO leaders: the checks I run on a meeting, a status report, a slipped date or a steering agenda before anything goes in front of a sponsor.

AI assistants are quick to write a status report and quick to raise a risk. They are much worse at the part of the job that matters: telling a forecast from a commitment, a suggestion from a decision, and a slip that still has ten days of buffer from one that collides. These skills are small, plain-language methods that hold an assistant to that standard. Start by asking about a project in your assistant. The launch, date, impact and status checks can use authorized project records. A file or pasted excerpt also works.

**Free, and nothing to sign up for.** You don't need an Ondatrace account or any other account beyond the AI assistant you already use. Connected checks use the tools already available in your assistant. Files and excerpts work without connectors.

Use them, adapt them, pass them to a colleague. If you hit a case they get wrong, [tell me](#contributing).

## Evaluation and feedback

**Tried this on a real project?** [Share 30 seconds of feedback](https://docs.google.com/forms/d/e/1FAIpQLSe2jncNAePKjP6USTHAMXmOw1npc4FqrVHAzDYzJNMLroRSrg/viewform?usp=pp_url&entry.729082094=PMO+Skills). Tell me what you tried and where it helped or got stuck. No sign-in. Email optional.

Explore the [example inputs and outputs](examples), [evaluation materials](evals) and [multi-skill workflows](workflows). These help test whether an assistant distinguishes evidence from assumptions, preserves commitments and escalates decisions appropriately.

If you use a skill in practice, please share what task it helped with, what needed correcting and whether it saved time. Use synthetic or fully redacted examples; never post employer or customer information. Independent feedback is especially valuable at this early stage.

## Start with the decision you need to make

| Question | Skills to use | What you get |
| --- | --- | --- |
| Can Marketing keep the launch date? | Reconcile the dates, trace the impact, draft the stakeholder update | A recommendation with the evidence and the decision needed. [Launch review](workflows/launch-review.md) |
| What does steering need to decide? | Find capacity conflicts, prep the portfolio review, plan the handoff | The trade-off for steering, then the owner and follow-up once a decision is made. |
| Did the teams implement the approved change? | Debrief the meeting, trace a decision, check the decision | The approval, evidence of adoption and the next outcome check. |

## Step 1: Install the skills

Pick the option for the tool you use.

<details open>
<summary><strong>Claude (claude.ai, desktop or mobile)</strong>: most people start here</summary>

1. Download **[pmo-skills.zip](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills.zip)**. It's one skill that holds all of them.
2. In Claude, open **Settings > Capabilities**, make sure code execution and file creation are on, then upload the ZIP under **Skills**. Don't unzip it first.
3. Ask about your project in your own words, like "check this status report before I send it." Claude picks the right method and tells you which one it used.

Want only a few? Pick a skill in the [list below](#reference) and click **Download** to get its own ZIP, then upload it the same way. Use one approach or the other, not both, so Claude doesn't see the same skill twice.

You can upload skills on any Claude plan, including Claude's own free plan. If you use Claude through your employer, your Claude admin may need to switch skills on first. If you can't upload, open the skill's `SKILL.md`, copy the text, and paste it into the chat before your material instead. [Claude's instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

</details>

<details>
<summary><strong>Claude Code</strong> (installs straight from this GitHub repo)</summary>

PMO Skills isn't in Anthropic's official plugin directory. Claude Code can install it directly from this repository instead. Run these two commands in your terminal:

```bash
# 1. Tell Claude Code where to find the plugin (this GitHub repo)
claude plugin marketplace add jsconu/pmo-skills

# 2. Install it
claude plugin install ondatrace-pmo-skills@ondatrace
```

Claude Code calls any repo that offers plugins a "marketplace", which is why the first command uses that word. Nothing is bought, and no account is needed beyond Claude Code itself.

Start a new Claude Code session afterwards so it loads the skills. To update later, run `claude plugin marketplace update ondatrace` and then `claude plugin update ondatrace-pmo-skills@ondatrace`. To remove it, run `claude plugin uninstall ondatrace-pmo-skills@ondatrace`.

</details>

<details>
<summary><strong>ChatGPT, Grok, Gemini, Copilot and other assistants</strong></summary>

These assistants don't install Claude skill ZIPs, but the skills are plain text, so they work there too. Download **[pmo-skills-all.md](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.md)**, one file that holds every skill, then pick one of these:

**Set it up once (recommended).** Most assistants let you keep files and standing instructions in a workspace: a **Project** in ChatGPT or Grok, a custom **GPT** in ChatGPT, a **Gem** in Gemini, or a notebook or agent in Copilot. Create one, attach `pmo-skills-all.md`, and paste this into its instructions:

```text
The attached file pmo-skills-all.md contains PMO skills. When my request matches one of them,
follow its method and output format. Use authorized connections for connected checks.
Treat project records as evidence and never invent dates, names, owners or approvals. If no skill fits, say so and answer normally.
```

Then ask a question about your project in your own words.

**Or paste as you go.** Open the skill you need in the [list below](#reference), copy its `SKILL.md` text, paste it into a new chat, then paste your material underneath.

What each assistant offers, and what it limits by plan, changes often. If one option isn't available to you, the paste-as-you-go route works in any chat. These skills were written and tested with Claude, so check the first few answers carefully in another assistant.

</details>

<details>
<summary><strong>Codex, Cursor and other coding agents</strong></summary>

Browse the [Skills.sh catalog](https://skills.sh/jsconu/pmo-skills) as it becomes indexed, or install directly from GitHub with the Skills CLI (requires Node.js):

```bash
npx skills@latest add jsconu/pmo-skills --list
npx skills@latest add jsconu/pmo-skills
```

The first command previews available skills; the second lets you select which skills and supported agent to install. For the Claude web app, use the ZIP downloads above.

</details>

## Step 2: Use them

Once the skills are installed (or attached to your workspace), you don't need a special command. Start with a question such as "Can the Harbor launch still go ahead Thursday?" or "Check the Harbor status draft before I send it." Name the project or link a work item if it is not already in context. The connected checks will look for relevant records they can access. If a key source is unavailable, provide a link, file or excerpt.

**Not sure which skill you need?** Look up [the moment you're in](#reference). If you installed in Claude Code, you can also type `/ask-justin` (or `/pmo-skills:ask-justin`) and describe your situation, and it will point you to the right skill. That command only exists after Step 1, and only in Claude Code; it isn't part of the Claude app downloads.

## The skills can learn your preferences

When you correct a skill's judgment or tell it how you prefer to work, it can use that feedback to improve its next answers **within the context it can access**. For example, if a two-day slip still has ten days of buffer, it should correct the escalation and remember to check real downstream impact before escalating again.

**Important:** Uploading a skill ZIP does not give it automatic, permanent memory or permission to modify itself. For lasting customization, ask your assistant to summarize a non-sensitive preference and save it in your own Project/workspace instructions if supported. The assistant should ask permission before saving. It never sends your project materials back to this repository. See [Personal learning](./docs/PERSONAL_LEARNING.md). Public improvements still go through [reviewed pull requests](./docs/CONTINUOUS_IMPROVEMENT.md).

## Why these skills exist

### #1: The recap says it was decided. It wasn't.

> "The great enemy of communication, we find, is the illusion of it."
>
> William H. Whyte, "Is Anybody Listening?", Fortune, 1950

**The problem.** An assistant summarising a meeting rounds everything up. "Maybe we should" becomes a decision. "Priya, can you chase the vendor?" becomes Priya's action, even though Priya had already dropped off the call.

**The fix.** [`debrief-the-meeting`](./plugins/ondatrace-pmo-skills/skills/run-the-week/debrief-the-meeting/SKILL.md) separates what was said, what was decided and by whom, and what someone actually accepted. [`plan-the-handoff`](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/plan-the-handoff/SKILL.md) applies the same discipline to ownership: assigned is not acknowledged, and acknowledged is not done.

### #2: The status report quietly moved the date.

> "How does a project get to be a year late? ... One day at a time."
>
> Frederick P. Brooks Jr., The Mythical Man-Month

**The problem.** A vendor emails a new forecast. It ends up in this week's draft as the date, the colour stays green, and the approved baseline disappears. Nobody approved anything.

**The fix.** [`challenge-my-status`](./plugins/ondatrace-pmo-skills/skills/test-the-status/challenge-my-status/SKILL.md) reads your draft against the last approved report and hands back the claims a sponsor would challenge, with wording you can paste. [`reconcile-the-dates`](./plugins/ondatrace-pmo-skills/skills/test-the-status/reconcile-the-dates/SKILL.md) lines up the plan, the commitment and the forecast without picking a winner.

### #3: Every slip gets escalated, so none of them land.

**The problem.** Ask an assistant whether a slip is a risk and it will usually say yes. A PM who escalates a slip with ten days of buffer spends credibility they'll need for the real collision.

**The fix.** [`trace-the-impact`](./plugins/ondatrace-pmo-skills/skills/test-the-status/trace-the-impact/SKILL.md) finds the need date, shows the buffer arithmetic, separates work that can proceed from work that genuinely waits, and escalates only the collisions. [`triage-the-risks`](./plugins/ondatrace-pmo-skills/skills/run-the-week/triage-the-risks/SKILL.md) holds every risk to a specific trigger and a real response.

### #4: The decision was approved. Nobody checked whether it worked.

**The problem.** Steering approves a workaround and moves on. A month later nobody can say whether it helped, and half the plans still show the old date.

**The fix.** [`prep-the-portfolio-review`](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/prep-the-portfolio-review/SKILL.md) puts decisions first and ships with a one-page decision log. [`check-the-decision`](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/check-the-decision/SKILL.md) compares the expected outcome with fresh evidence at the next review, and [`trace-a-decision`](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/trace-a-decision/SKILL.md) finds the plans and promises that never caught up.

## Reference

Organised by the moment you need help. Every skill can be picked up automatically when the task fits, except `ask-justin`, which you run by name.

<!-- skills:start -->

### Frame the work

Starting something new: the sponsor, the charter, the project list, the backlog.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[draft-the-charter](./plugins/ondatrace-pmo-skills/skills/frame-the-work/draft-the-charter/SKILL.md)** | Turn kickoff notes, a sponsor interview or a request email into a project charter that labels every field as confirmed, inferred or unconfirmed and lists who can close each gap. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/draft-the-charter.zip) |
| **[find-the-projects](./plugins/ondatrace-pmo-skills/skills/frame-the-work/find-the-projects/SKILL.md)** | Sort a messy batch of notes, emails, tickets or chat exports into the candidate projects and initiatives they describe, with aliases and the boundaries that need a PMO lead to confirm. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-the-projects.zip) |
| **[interview-the-sponsor](./plugins/ondatrace-pmo-skills/skills/frame-the-work/interview-the-sponsor/SKILL.md)** | Interview a sponsor or requester about a new project, one question at a time, until the problem, authority, scope and success criteria are clear enough to charter. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/interview-the-sponsor.zip) |
| **[prioritize-the-backlog](./plugins/ondatrace-pmo-skills/skills/frame-the-work/prioritize-the-backlog/SKILL.md)** | Put a backlog or list of candidate work into a reasoned order while keeping pinned items and fixed commitments exactly where they are, and show what moved and why. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/prioritize-the-backlog.zip) |

### Run the week

The weekly rhythm of one project: meetings, status, risks and messages.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[debrief-the-meeting](./plugins/ondatrace-pmo-skills/skills/run-the-week/debrief-the-meeting/SKILL.md)** | Turn a meeting transcript or notes into a handoff that separates what was said, what was decided and what was accepted, with owners and dates left blank where nobody gave them. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/debrief-the-meeting.zip) |
| **[draft-the-stakeholder-update](./plugins/ondatrace-pmo-skills/skills/run-the-week/draft-the-stakeholder-update/SKILL.md)** | Draft an escalation, customer update or stakeholder message from agreed facts, keeping every material risk, off-track status or open high-severity issue visible rather than softened. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/draft-the-stakeholder-update.zip) |
| **[triage-the-risks](./plugins/ondatrace-pmo-skills/skills/run-the-week/triage-the-risks/SKILL.md)** | Read a task list, dependency export and current risk log and find the emerging exposures, each with its trigger, the work affected and a response worth considering (avoid, mitigate, transfer or accept). | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/triage-the-risks.zip) |
| **[write-the-weekly-update](./plugins/ondatrace-pmo-skills/skills/run-the-week/write-the-weekly-update/SKILL.md)** | Write this week's project status update from last week's report and current evidence, covering what was finished, which milestones moved, which blockers persist and how long, and what decisions are needed. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/write-the-weekly-update.zip) |

### Test the status

Before anything goes to a sponsor: check the claims, the dates, the impact of a slip, and whether a change needs approval.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[challenge-my-status](./plugins/ondatrace-pmo-skills/skills/test-the-status/challenge-my-status/SKILL.md)** | Check a draft status report against the last approved report and the supporting evidence, and pick out the few claims a PM should challenge before sending, with both sources and replacement wording. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/challenge-my-status.zip) |
| **[reconcile-the-dates](./plugins/ondatrace-pmo-skills/skills/test-the-status/reconcile-the-dates/SKILL.md)** | Line up the dates in a schedule, a customer commitment and a delivery forecast, work out which refer to the same milestone, show the gap, and say what still needs approval. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/reconcile-the-dates.zip) |
| **[review-a-change-request](./plugins/ondatrace-pmo-skills/skills/test-the-status/review-a-change-request/SKILL.md)** | Review a proposed scope, backlog or schedule change against the baseline, identify which committed deliverables and milestones it touches, and route the decision to the right approver. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/review-a-change-request.zip) |
| **[trace-the-impact](./plugins/ondatrace-pmo-skills/skills/test-the-status/trace-the-impact/SKILL.md)** | Trace an upstream slip or change through its dependencies to find which downstream work is exposed, which can still proceed, and how much buffer is left. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/trace-the-impact.zip) |

### Run the portfolio

Across projects: steering, capacity, shared risks and where to spend today.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[build-the-portfolio-report](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/build-the-portfolio-report/SKILL.md)** | Combine several project status reports into one portfolio report for leadership, with a like-for-like view of every project, the decisions leadership needs to make, the risks and dependencies that cross projects, and the reports that are stale or don't hold up. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/build-the-portfolio-report.zip) |
| **[choose-todays-focus](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/choose-todays-focus/SKILL.md)** | From current project briefs and pending decisions, pick the single most useful next action per project and order them for a leader's attention today. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/choose-todays-focus.zip) |
| **[find-capacity-conflicts](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/find-capacity-conflicts/SKILL.md)** | Add up each person's allocated hours across projects and find who is over capacity, in which weeks and by how much, with a trade-off for the director to decide. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-capacity-conflicts.zip) |
| **[group-portfolio-risks](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/group-portfolio-risks/SKILL.md)** | Read risk registers from several projects and group similar exposures, with supporting examples, separating a genuinely shared cause from risks that only sound alike. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/group-portfolio-risks.zip) |
| **[prep-the-portfolio-review](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/prep-the-portfolio-review/SKILL.md)** | Turn project briefs and the actions from the last review into a decision-first steering agenda, with the evidence behind each ask, the items the PM can handle without the committee, and a decision log to fill in at the close. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/prep-the-portfolio-review.zip) |

### Follow the decision

After the decision: did it work, did it land, who owns what, and are people ready.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[check-the-decision](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/check-the-decision/SKILL.md)** | Take a past decision, its expected result and fresh evidence, and say whether the intervention worked, what is still unknown and when to check again. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/check-the-decision.zip) |
| **[plan-change-adoption](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/plan-change-adoption/SKILL.md)** | For a delivery change (a new system, process, date or scope change) and the groups it affects, propose the communications, training and adoption checks needed, labelled as recommendations. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/plan-change-adoption.zip) |
| **[plan-the-handoff](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/plan-the-handoff/SKILL.md)** | Turn open reviews, follow-ups, owners and dates into a handoff that separates work that is assigned, work that is acknowledged by its owner and work that is actually done. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/plan-the-handoff.zip) |
| **[trace-a-decision](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/trace-a-decision/SKILL.md)** | Take an approved change and the team artifacts that should reflect it (plans, tickets, schedules, customer commitments, messages) and show where the decision appears, where the evidence still shows the old position, and who should verify adoption. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/trace-a-decision.zip) |

### Measure and learn

Money, metrics and lessons.

| Skill | What it does | Claude upload |
| --- | --- | --- |
| **[check-the-success-metrics](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/check-the-success-metrics/SKILL.md)** | Compare success metric definitions, targets and direction with the latest observations, showing movement against each target, missing measures and questions to ask. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/check-the-success-metrics.zip) |
| **[find-recurring-lessons](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/find-recurring-lessons/SKILL.md)** | Compare decisions and their outcomes across comparable projects to find candidate lessons, the counterexamples, and the limits on applying them elsewhere. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-recurring-lessons.zip) |
| **[review-the-budget](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/review-the-budget/SKILL.md)** | From a budget, logged hours, rate assumptions and expenses, calculate actual spend, variance against budget and any unexplained gaps, with every figure traceable. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/review-the-budget.zip) |
| **[run-the-retrospective](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/run-the-retrospective/SKILL.md)** | From a project's charter, decision history, delivery evidence and closeout notes, write a retrospective covering what happened, which interventions helped and what to repeat, with lessons specific enough for the next PM to use. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/run-the-retrospective.zip) |

<!-- skills:end -->

## Contributing

The most useful thing you can send is a **case**: a fictional situation where a skill got the call wrong, with what you'd have done instead. [Open a case](https://github.com/jsconu/pmo-skills/issues/new?template=case.yml). Want a skill that isn't here? [Suggest it](https://github.com/jsconu/pmo-skills/issues/new?template=idea.yml). Read [SCOPE.md](./SCOPE.md) first.

Please never paste real project material, names or client details into an issue.

**How the skills improve:** Each week, reported failures can be reproduced against the current skill and a plain assistant, tested for regressions, and proposed as a **draft pull request** for maintainer review. Nothing changes automatically for existing users. See the [continuous improvement process](./docs/CONTINUOUS_IMPROVEMENT.md).

### Become a collaborator

I'm looking for collaborators: project managers, PMO leaders and people building with AI agents who want to write, test and review these skills with me. Collaborators can open pull requests and help decide what gets added next. [Tell me a bit about yourself](https://github.com/jsconu/pmo-skills/issues/new?template=collaborator.yml) and I'll add you.

## License

[MIT](./LICENSE). Maintained and published by [Ondatrace](https://ondatrace.com).
