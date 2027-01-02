# PMO Skills | AI skills for project managers and team leads

[![PMO Skills filtered downloads](https://raw.githubusercontent.com/jsconu/Ondatrace-Overview/master/ai-skills/pmo-downloads.svg)](https://github.com/jsconu/Ondatrace-Overview#ai-skill-downloads "GitHub file downloads with likely bulk tests excluded")

Check a status report before it goes to a sponsor, find out who agreed to an action, or see whether a slipped date changes the launch. No Ondatrace account required.

The plugin approved for the **[Claude Marketplace](https://claude.ai/customize/plugins/id/9704a3e2-8378-4e2d-bd80-1cc4493dd013%40anthropic-plugin-directory?via=directory)** includes **26 skills**. You get the same 25 project management skills available in the downloads, plus [`ask-justin`](./plugins/ondatrace-pmo-skills/skills/start-here/ask-justin/SKILL.md), a guide that helps you choose one.

**[Download one ZIP for Claude](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills.zip)** · **[Get one Markdown file for ChatGPT and other assistants](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.md)**

[Setup instructions](#step-1-install-the-skills) · [25 downloadable skills](#reference) · [Updates](#staying-up-to-date) · [Contribute](#contributing)

## Try one in five minutes

Pick a question, copy the boxed text into a new chat and compare the result with the worked answer. Each example uses fictional records. You can try all three without installing anything or connecting a work account.

| Question | What a good answer catches |
| --- | --- |
| [Can I still report green?](examples/challenge-my-status.md) | A vendor forecast quietly replaced the date the sponsor approved. |
| [Who owns the follow-up?](examples/debrief-the-meeting.md) | Someone suggested an owner. Did that person accept? |
| [Should I escalate a vendor delay?](examples/trace-the-impact.md) | The remaining buffer may protect the next milestone. |

**Want to save these exercises?** Click **☆ Star** [at the top of the repository](https://github.com/jsconu/pmo-skills) or bookmark this page. For release alerts, choose **Watch > Custom > Releases** on GitHub.

## PMO Skills with agents

**[Download the full Claude plugin](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-with-agents.zip)** or use the Claude Code installation below. The plugin includes the 25 PM methods, Ask Justin and both agent workflows. Upload the intact ZIP as a plugin in a client that supports custom plugins. The individual skill uploads and Markdown edition remain skills only.

| Agent workflow | Try asking | What you need |
| --- | --- | --- |
| [Delivery Agents](./plugins/ondatrace-pmo-skills/skills/ondatrace-shared-memory/SKILL.md) | “Help me set up shared project memory for my PMs and review what goes into the portfolio.” | SharePoint and Microsoft 365 access. PMs approve what they share. |
| [Org Agents](./plugins/ondatrace-pmo-skills/skills/work-hub/SKILL.md) | “Interview me about my responsibilities and build my morning brief.” | Python 3.10+ and a folder you choose. Team sharing is optional. |

These workflows can write files. Review the [Delivery](https://github.com/jsconu/ondatrace-delivery-agents/blob/main/plugin/PRIVACY.md) and [Org](https://github.com/jsconu/ondatrace-work-agents/blob/main/plugin/PRIVACY.md) privacy notes before connecting a team folder.

## Start with the decision you need to make

| Question | Skills to use | What you get |
| --- | --- | --- |
| Can Marketing keep the launch date? | Reconcile the dates, trace the impact, draft the stakeholder update | A recommendation with the evidence and the decision needed. [Launch review](workflows/launch-review.md) |
| What does steering need to decide? | Find capacity conflicts, prep the portfolio review, plan the handoff | The trade-off for steering, then the owner and follow-up once a decision is made. |
| Did the teams implement the approved change? | Debrief the meeting, trace a decision, check the decision | The approval, evidence of adoption and the next outcome check. |

## Step 1: Install the skills

Pick the option for the tool you use. [Skip to coding agents](#codex-cursor-and-other-coding-agents). Prefer individual uploads? [Download the bundle of separate ZIPs](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.zip).

<details open>
<summary><strong>Claude app</strong></summary>

1. Download **[pmo-skills.zip](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills.zip)**. It's one skill that holds all of them.
2. In Claude, open [Plugins](https://claude.ai/plugins), choose **Add > Upload plugin** and upload the ZIP as it is. If your sidebar shows **Customize**, use **Customize > Skills > + > Create skill > Upload a skill**. Enable the skill.
3. Ask about your project in your own words, like "check this status report before I send it." Claude picks the right method and tells you which one it used.

Want only a few? Pick a skill in the [list below](#reference) and click **Download** to get its own ZIP, then upload it the same way. Use one approach or the other, not both, so Claude doesn't see the same skill twice.

If your organization restricts uploads, check [Claude's setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) or use the paste option below.

</details>

<details>
<summary><strong>Claude Code</strong> (installs straight from this GitHub repo)</summary>

To install PMO Skills directly from this repository, run these two commands in your terminal:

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

Download **[pmo-skills-all.md](https://github.com/jsconu/pmo-skills/releases/latest/download/pmo-skills-all.md)**, one file that holds every skill, then pick one of these:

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

### Codex, Cursor and other coding agents

[![Skills CLI install](https://img.shields.io/badge/Skills_CLI-Install-0d9488)](https://github.com/vercel-labs/skills)

Use the Skills CLI with Node.js to preview and install skills from GitHub.

```bash
npx skills@latest add jsconu/pmo-skills --list
npx skills@latest add jsconu/pmo-skills
```

The first command previews available skills; the second lets you select which skills and supported agent to install. For the Claude web app, use the ZIP downloads above.

## Step 2: Use them

Once the skills are installed (or attached to your workspace), you don't need a special command. Start with a question such as "Can the Harbor launch still go ahead Thursday?" or "Check the Harbor status draft before I send it." Name the project or link a work item if it is not already in context. The connected checks will look for relevant records they can access. If a key source is unavailable, provide a link, file or excerpt.

**Not sure which skill you need?** [Browse by task](#reference). In Claude Code, type `/`, select the plugin's `ask-justin` skill and describe your situation. This guide is separate from the 25 downloadable skills.

## Staying up to date

Check the [latest release](https://github.com/jsconu/pmo-skills/releases/latest) and [changelog](CHANGELOG.md) before updating. Keep a copy of your own instructions so you can reuse them.

- In the **Claude app**, download the latest ZIP, replace your older upload and check that only one copy is enabled.
- In **ChatGPT and other assistants**, replace the attached `pmo-skills-all.md` file in your workspace or use the latest text in a new chat.
- For **Claude Code**, follow the update commands in [Step 1](#step-1-install-the-skills), then start a new session.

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

Browse the 25 downloadable skills by task. The Claude Code plugin also includes `ask-justin` to help you choose.

<!-- skills:start -->

### Frame the work

Starting something new: the sponsor, the charter, the project list, the backlog.

| Skill | What it does | Download |
| --- | --- | --- |
| **[draft-the-charter](./plugins/ondatrace-pmo-skills/skills/frame-the-work/draft-the-charter/SKILL.md)** | Turn kickoff notes, a sponsor interview or a request email into a project charter that labels every field as confirmed, inferred or unconfirmed and lists who can close each gap. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/draft-the-charter.zip) |
| **[find-the-projects](./plugins/ondatrace-pmo-skills/skills/frame-the-work/find-the-projects/SKILL.md)** | Sort a messy batch of notes, emails, tickets or chat exports into the candidate projects and initiatives they describe, with aliases and the boundaries that need a PMO lead to confirm. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-the-projects.zip) |
| **[interview-the-sponsor](./plugins/ondatrace-pmo-skills/skills/frame-the-work/interview-the-sponsor/SKILL.md)** | Interview a sponsor or requester about a new project, one question at a time, until the problem, authority, scope and success criteria are clear enough to charter. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/interview-the-sponsor.zip) |
| **[prioritize-the-backlog](./plugins/ondatrace-pmo-skills/skills/frame-the-work/prioritize-the-backlog/SKILL.md)** | Put a backlog or list of candidate work into a reasoned order while keeping pinned items and fixed commitments exactly where they are, and show what moved and why. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/prioritize-the-backlog.zip) |

### Run the week

The weekly rhythm of one project: meetings, status, risks and messages.

| Skill | What it does | Download |
| --- | --- | --- |
| **[debrief-the-meeting](./plugins/ondatrace-pmo-skills/skills/run-the-week/debrief-the-meeting/SKILL.md)** | Turn a meeting transcript or notes into a handoff that separates what was said, what was decided and what was accepted, with owners and dates left blank where nobody gave them. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/debrief-the-meeting.zip) |
| **[draft-the-stakeholder-update](./plugins/ondatrace-pmo-skills/skills/run-the-week/draft-the-stakeholder-update/SKILL.md)** | Draft an escalation, customer update or stakeholder message from agreed facts, keeping every material risk, off-track status or open high-severity issue visible rather than softened. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/draft-the-stakeholder-update.zip) |
| **[triage-the-risks](./plugins/ondatrace-pmo-skills/skills/run-the-week/triage-the-risks/SKILL.md)** | Read a task list, dependency export and current risk log and find the emerging exposures, each with its trigger, the work affected and a response worth considering (avoid, mitigate, transfer or accept). | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/triage-the-risks.zip) |
| **[write-the-weekly-update](./plugins/ondatrace-pmo-skills/skills/run-the-week/write-the-weekly-update/SKILL.md)** | Write this week's project status update from last week's report and current evidence, covering what was finished, which milestones moved, which blockers persist and how long, and what decisions are needed. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/write-the-weekly-update.zip) |

### Test the status

Before anything goes to a sponsor: check the claims, the dates, the impact of a slip, and whether a change needs approval.

| Skill | What it does | Download |
| --- | --- | --- |
| **[challenge-my-status](./plugins/ondatrace-pmo-skills/skills/test-the-status/challenge-my-status/SKILL.md)** | Check a draft status report against the last approved report and the supporting evidence, and pick out the few claims a PM should challenge before sending, with both sources and replacement wording. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/challenge-my-status.zip) |
| **[reconcile-the-dates](./plugins/ondatrace-pmo-skills/skills/test-the-status/reconcile-the-dates/SKILL.md)** | Line up the dates in a schedule, a customer commitment and a delivery forecast, work out which refer to the same milestone, show the gap, and say what still needs approval. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/reconcile-the-dates.zip) |
| **[review-a-change-request](./plugins/ondatrace-pmo-skills/skills/test-the-status/review-a-change-request/SKILL.md)** | Review a proposed scope, backlog or schedule change against the baseline, identify which committed deliverables and milestones it touches, and route the decision to the right approver. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/review-a-change-request.zip) |
| **[trace-the-impact](./plugins/ondatrace-pmo-skills/skills/test-the-status/trace-the-impact/SKILL.md)** | Trace an upstream slip or change through its dependencies to find which downstream work is exposed, which can still proceed, and how much buffer is left. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/trace-the-impact.zip) |

### Run the portfolio

Across projects: steering, capacity, shared risks and where to spend today.

| Skill | What it does | Download |
| --- | --- | --- |
| **[build-the-portfolio-report](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/build-the-portfolio-report/SKILL.md)** | Combine several project status reports into one portfolio report for leadership, with a like-for-like view of every project, the decisions leadership needs to make, the risks and dependencies that cross projects, and the reports that are stale or don't hold up. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/build-the-portfolio-report.zip) |
| **[choose-todays-focus](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/choose-todays-focus/SKILL.md)** | From current project briefs and pending decisions, pick the single most useful next action per project and order them for a leader's attention today. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/choose-todays-focus.zip) |
| **[find-capacity-conflicts](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/find-capacity-conflicts/SKILL.md)** | Add up each person's allocated hours across projects and find who is over capacity, in which weeks and by how much, with a trade-off for the director to decide. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-capacity-conflicts.zip) |
| **[group-portfolio-risks](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/group-portfolio-risks/SKILL.md)** | Read risk registers from several projects and group similar exposures, with supporting examples, separating a genuinely shared cause from risks that only sound alike. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/group-portfolio-risks.zip) |
| **[prep-the-portfolio-review](./plugins/ondatrace-pmo-skills/skills/run-the-portfolio/prep-the-portfolio-review/SKILL.md)** | Turn project briefs and the actions from the last review into a decision-first steering agenda, with the evidence behind each ask, the items the PM can handle without the committee, and a decision log to fill in at the close. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/prep-the-portfolio-review.zip) |

### Follow the decision

After the decision: did it work, did it land, who owns what, and are people ready.

| Skill | What it does | Download |
| --- | --- | --- |
| **[check-the-decision](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/check-the-decision/SKILL.md)** | Take a past decision, its expected result and fresh evidence, and say whether the intervention worked, what is still unknown and when to check again. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/check-the-decision.zip) |
| **[plan-change-adoption](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/plan-change-adoption/SKILL.md)** | For a delivery change (a new system, process, date or scope change) and the groups it affects, propose the communications, training and adoption checks needed, labelled as recommendations. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/plan-change-adoption.zip) |
| **[plan-the-handoff](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/plan-the-handoff/SKILL.md)** | Turn open reviews, follow-ups, owners and dates into a handoff that separates work that is assigned, work that is acknowledged by its owner and work that is actually done. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/plan-the-handoff.zip) |
| **[trace-a-decision](./plugins/ondatrace-pmo-skills/skills/follow-the-decision/trace-a-decision/SKILL.md)** | Take an approved change and the team artifacts that should reflect it (plans, tickets, schedules, customer commitments, messages) and show where the decision appears, where the evidence still shows the old position, and who should verify adoption. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/trace-a-decision.zip) |

### Measure and learn

Money, metrics and lessons.

| Skill | What it does | Download |
| --- | --- | --- |
| **[check-the-success-metrics](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/check-the-success-metrics/SKILL.md)** | Compare success metric definitions, targets and direction with the latest observations, showing movement against each target, missing measures and questions to ask. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/check-the-success-metrics.zip) |
| **[find-recurring-lessons](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/find-recurring-lessons/SKILL.md)** | Compare decisions and their outcomes across comparable projects to find candidate lessons, the counterexamples, and the limits on applying them elsewhere. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/find-recurring-lessons.zip) |
| **[review-the-budget](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/review-the-budget/SKILL.md)** | From a budget, logged hours, rate assumptions and expenses, calculate actual spend, variance against budget and any unexplained gaps, with every figure traceable. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/review-the-budget.zip) |
| **[run-the-retrospective](./plugins/ondatrace-pmo-skills/skills/measure-and-learn/run-the-retrospective/SKILL.md)** | From a project's charter, decision history, delivery evidence and closeout notes, write a retrospective covering what happened, which interventions helped and what to repeat, with lessons specific enough for the next PM to use. | [Download](https://github.com/jsconu/pmo-skills/releases/latest/download/run-the-retrospective.zip) |

<!-- skills:end -->

## Evaluation and feedback

**Tried a skill?** [Share 30 seconds of feedback](https://docs.google.com/forms/d/e/1FAIpQLSe2jncNAePKjP6USTHAMXmOw1npc4FqrVHAzDYzJNMLroRSrg/viewform?usp=pp_url&entry.729082094=PMO+Skills). Tell me what worked or where you got stuck. Use fictional examples only. No sign-in. Email optional.

Explore the [example inputs and outputs](examples), [evaluation materials](evals) and [multi-skill workflows](workflows). These help test whether an assistant distinguishes evidence from assumptions, preserves commitments and escalates decisions appropriately.

## Contributing

The most useful contribution is a fictional example where a skill got the call wrong. [Report a case](https://github.com/jsconu/pmo-skills/issues/new?template=case.yml) and explain what you would have done. For a new skill, check [the scope](SCOPE.md) and [suggest an idea](https://github.com/jsconu/pmo-skills/issues/new?template=idea.yml).

Share only fictional examples. Leave out employer records, customer data and real names. Read the [contribution guide](CONTRIBUTING.md) before opening a pull request.

**How the skills improve:** Each week, reported failures can be reproduced against the current skill and a plain assistant, tested for regressions, and proposed as a **draft pull request** for maintainer review. Nothing changes automatically for existing users. See the [continuous improvement process](./docs/CONTINUOUS_IMPROVEMENT.md).

### Become a collaborator

Project managers, PMO leaders and AI builders can [introduce themselves](https://github.com/jsconu/pmo-skills/issues/new?template=collaborator.yml) to help write and test skills.

## Contributors

Maintained by [Justin Scoville](https://github.com/jsconu). Thank you to everyone who tests a scenario, reports a missed detail or improves a skill. [See code and documentation contributors](https://github.com/jsconu/pmo-skills/graphs/contributors).

## License

PM methods and Ask Justin use [MIT](./LICENSE). The bundled agent workflows use [AGPL-3.0-only](./plugins/ondatrace-pmo-skills/SOURCES.md). Maintained and published by [Ondatrace](https://ondatrace.com).
