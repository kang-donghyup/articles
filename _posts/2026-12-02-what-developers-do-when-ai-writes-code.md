---
title: "What Do Developers Actually Do When AI Writes the Code?"
date: 2026-12-02 00:00:00 +0900
description: "What developers' working lives in 2026 reveal about delegation, verification, the disappearance of easy work, and the difference between producing more software and reducing human labor."
---

*How AI is changing the work of software development — and why getting more done, doing less work, and having an easier job are no longer necessarily the same thing.*

In an [interview recorded on November 16, 2026, and published on November 29](https://simonwillison.net/2026/Nov/29/lennys-podcast/), Simon Willison, co-creator of Django, described an unexpected consequence of becoming substantially more productive with AI.

Previously, he could spend several relatively comfortable hours tidying up tests and restructuring familiar code. Agents could now complete such work in a fraction of that time. Much of the easier decision-making could be delegated as well. The decisions left for him were increasingly the difficult ones.

The problem was not that AI could not do the easy parts of his job. It was that it could.

That same month, **Frank Rousseau**, who develops Kitsu, a production management application for animation, games, and visual effects, [described ten months of agent-assisted development](https://blog.frankrousseau.fr/agentic-coding-on-an-open-source-project/).

His five-person company had migrated approximately 300 frontend components, added 6,500 tests, addressed longstanding problems, and dispensed with individual manual code reviews for certain changes. He reported approximately 20,000 daily users and a monthly cost of $600 for three AI subscriptions.

Both were describing real work, and neither experience can be explained by the amount of AI-generated code alone.

**What happens to the work of developing software when much of its implementation is no longer performed by the developer?**

*Disclosure: AI was used extensively in researching, synthesizing, drafting, and revising this article. The analysis draws on firsthand accounts and research published in 2026, prioritizing work actually observed during 2026 rather than treating the publication date of an older experiment as evidence of contemporary practice. It is not an original experiment or a systematic literature review.*

## 1. Developers are already delegating more than code writing

The [2026 Stack Overflow Developer Survey](https://survey.stackoverflow.co/2026/knowledge/data), conducted from June 23 to August 5, asked respondents which activities they had delegated to AI tools or agents during the preceding 30 days. Among the 13,756 respondents to that question, selected responses were:

| Activity delegated | Respondents |
|---|---:|
| Writing, editing, or generating code | 72.9% |
| Debugging and troubleshooting | 62.2% |
| Writing or maintaining tests | 50.6% |
| Writing or updating documentation | 48.3% |
| Reviewing code or technical changes | 44.9% |
| Technical design and architecture decisions | 26.4% |
| Planning, scoping, or estimating work | 25.2% |
| Deploying or releasing software | 9.8% |
| None of the survey's options | 16.4% |

These are multiple-choice responses from a voluntary survey. They indicate whether an activity was delegated, not the proportion completed by AI, whether the work succeeded, or whether someone checked it. The question also includes AI tools other than autonomous agents.

[JetBrains' survey of more than 15,000 professional developers](https://blog.jetbrains.com/research/2026/08/how-much-code-do-developers-really-let-agents-write/), conducted between May and July, found that more than half reported writing less than 20% of their code without AI assistance. About one in five reported writing none without assistance. Roughly 22% said agents generated more than 80% of their code entirely.

Writing no code *without assistance* is not the same as writing no code *personally*. Neither response establishes that development as a whole has become autonomous.

In a separate Stack Overflow question, 34.7% of 12,039 respondents reported manually selecting files and documents to provide to AI. Others maintained personal notes or asked colleagues where information could be found. These are activities the proportion of AI-generated code does not capture; the survey does not establish that AI created them.

Someone who delegates a task and returns an hour later to a finished implementation is in a different situation from someone who spends that hour directing the agent through every difficulty. Both can say AI wrote all their code.

Three things therefore need to be distinguished: **humans writing less code, more code being produced, and less human labor being required to produce acceptable software.**

The first two do not establish the third. Nor does the continued involvement of a human prove that automation has failed.

## 2. Developers who use the same technology are working in remarkably different ways

Individual developers and small teams provide useful comparisons: they must live with their software, often using tools available to other developers.

### Letting AI work without interrupting the human

In February, **Mitchell Hashimoto**, creator of Vagrant, Terraform, and Ghostty, described his approach in [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey).

He learned to delegate selected investigations and implementations while working on something else, reducing interruptions from agent notifications. The objective was not maximum agent activity but useful delegation that preserved his concentration.

### Not every change requires the same kind of review

Rousseau's five-person team illustrates a different approach. The review process depends on the kind of change being made:

| Kind of change | Review practice |
|---|---|
| Small changes | Can be merged after automated CI checks pass |
| Large cleanup operations | Tests and product-level checks rather than reading every change |
| Ordinary changes | AI-assisted review |
| Critical code | Direct human review and iteration |

Continuous integration (CI) automatically builds and checks changes. For larger cleanup work, Rousseau relies partly on the product manager to check the result before release. For critical code he retains direct review. His self-reported experience documents several degrees of automation in an operating business, not independently measured quality or labor savings.

### The maintainer who retains the final decision

In [A Human in Control](https://daniel.haxx.se/blog/2026/06/10/a-human-in-control/), published in June, **Daniel Stenberg**, creator of the widely used networking tool curl, recognized that AI review can discover problems he misses while maintaining human judgment over accepted changes.

A final human decision does not mean review labor has remained unchanged. AI can remove a lengthy investigation; it can also increase the number of changes that require the maintainer's attention.

### The same person delegates differently in different projects

**Charlie Marsh**, whose company Astral develops Python tools including Ruff and uv, gave a particularly revealing account in a [February interview](https://opensource.posit.co/resources/videos/2026-02-25_more-productive-but-a-lot-less-fun-with-charlie-marsh/).

His expectations differed between a Python type checker, a product frontend, and a script intended to extract some data. A degree of unsupervised implementation he considered acceptable in one project could be detrimental in another.

The comparison is within the same person, although the projects are not controlled experimental conditions. The software's purpose, the consequences of failure, and the need for future maintenance all affect the appropriate level of involvement.

### Some experienced users also decide to stop

A developer writing as **Bustikiller** described [a month without AI](https://blog.bustikiller.com/2026/09/25/one-month-without-ai.html) in September.

After intensive agent use, he found himself trying to understand several concurrent changes in an unfamiliar codebase. Implementation could finish quickly while his own review and comprehension delayed completion. A testing problem discovered by a colleague contributed to his decision to return to direct development.

The account does not establish that stopping AI improved objective productivity. It shows that withdrawal is a real response to the costs of a workflow — one that studies of current agent users can miss.

## 3. The same people can experience both a lighter workload and demanding supervision

On November 6, Wu and colleagues published [From Delegation to Action Approval](https://arxiv.org/html/2611.10058v1), a study of 203 current coding-agent users surveyed in August and September. The participants included industry developers, freelancers, and independent developers.

| Reported experience | Respondents |
|---|---:|
| Overall workload decreased with AI | 83% |
| Mental effort required for tasks decreased | 72% |
| At least five of ten supervisory activities were very or extremely mentally demanding | 63% |

The overlap is particularly interesting.

**101 of the 203 developers — approximately half the entire sample — reported both a reduction in workload and high mental demands in at least five supervisory activities.**

This is a direct overlap within the same individuals, not a comparison of unrelated surveys. The study is an exploratory preprint using a non-random, self-report sample of current users; it does not measure working hours, establish effects on mental health, or represent people who have abandoned agents.

The same research found that developers sometimes chose to do work themselves because they considered it faster or easier (59%), wanted to understand the problem or practice a skill (51%), or felt that explaining and correcting an agent's work would be more burdensome (38%). These are reported reasons, not measured speed comparisons.

Success rates calculated from the tasks people choose to give agents do not capture the work they decide not to delegate. A productive workflow need not maximize the amount of AI involvement. It should make that involvement worthwhile.

## 4. Not reading the code and no longer needing to read it are different things

Willison described accepting the output of familiar categories of AI work without personally reading the code in a [March interview](https://simonwillison.net/2026/Mar/14/pragmatic-summit/). Rousseau's experience shows that some changes can also reach a maintained product without individual manual review.

This should not be dismissed as inherently irresponsible. Developers have long depended on software they have not personally inspected in its entirety. The purpose of a review matters more than the historical way in which it was performed.

But consider five ways a developer could stop reading code changes.

| What happens to the previous review? | Consequence |
|---|---|
| An adequate automated check performs its function | The manual activity may genuinely disappear |
| Another engineer checks the change | Work moves to someone else |
| The product manager checks it before release | Work moves to a later stage and possibly another person |
| A redesign removes the behavior that required checking | The original check may become unnecessary |
| The previously checked property is no longer required | The acceptance criteria have changed |

In every case, the original developer reads less code. The implications for total labor and quality differ, and several mechanisms may operate within one change.

Automated replacement and redesign can genuinely eliminate manual labor. Transfer or postponement may also save total labor, but a reduction for the original developer does not establish it. And lowering the quality requirement can be sensible for a disposable script without demonstrating that the previous standard was met more efficiently.

The same applies to an AI-generated financial report: moving reconciliation to another employee, automating it reliably, and simply no longer performing it are three different changes.

**The question is not whether a particular human action has disappeared, but whether the function it served has been replaced, transferred, postponed, made unnecessary, or left unfulfilled.**

## 5. The authority developers grant to AI does not necessarily reflect the work they are doing

Do developers consistently adjust autonomy to the task? Wu and colleagues analyzed the variation in reported autonomy across eleven activities.

| Source of variation | Estimated share |
|---|---:|
| Differences between developers | 27.6% |
| Differences between average activity categories | 2.1% |
| Remaining variation | 70.3% |

The 95% confidence intervals for the first two estimates were 22.7–32.7% and 0.4–4.8%. Broad categories such as debugging include tasks of very different risk, and much variation remains unexplained. Personal habits and permission settings may matter; this does not establish that task risk is unimportant.

Another finding is even more revealing. Of the 105 participants who said they carefully reviewed most or all generated code, 64 — approximately 61% — also reported frequently approving at least one kind of agent action without adequately reviewing it.

Inspecting the resulting code is not the same as inspecting what the agent did. Changes to the development environment, for instance, need not appear in the final code proposal.

This does not prove statistical independence or imply that every action requires approval. Of 175 free-text responses about conditions for greater autonomy, 104 mentioned permission boundaries, observability, or recoverability — concerns that better model accuracy alone does not resolve.

Four questions should therefore be distinguished: what degree of autonomy is appropriate, what the developer thinks is appropriate, what authority the agent actually receives, and what can be established about the result.

A developer may intend to retain control while routinely approving actions without examination. Another may allow independent execution within a restricted environment, with fewer interruptions and more effective control over the consequences.

**The number of times a person intervenes is not a reliable measure of how much control that person retains.**

## 6. An agent can take longer to finish a task while saving its developer time

In February, [METR announced a change to its developer productivity experiment design](https://metr.org/blog/2026-02-24-uplift-update/). Developers working on other tasks while agents ran made time difficult to attribute, while reluctance to work without AI introduced selection concerns.

Consider a hypothetical task requiring 30 minutes of manual development. An agent takes 40 minutes to deliver an acceptable result, requiring five minutes of initial direction and five minutes of final review. The intervening 30 minutes can be used for independent work.

| Measurement | Manual development | Delegated development |
|---|---:|---:|
| Time until task A is completed | 30 min | 40 min |
| Human labor spent on task A | 30 min | 10 min |
| Time available for independent task B | 0 min | 30 min |

The agent is slower at delivering A, yet the human has spent two-thirds less time performing A. Depending on what B accomplishes, the value of everything produced may be considerably greater.

Now suppose that the agent frequently requires the developer's attention during those 30 minutes. Even if the actual interactions are brief, the developer may be unable to concentrate on B or comfortably leave the computer. Ten minutes of recorded interaction no longer describes the full cost.

There are three distinct kinds of time: direct human work, time constrained by the need to remain available, and elapsed time until the task is complete. Other productive work performed during a waiting period must not be counted twice.

This explains Hashimoto's emphasis on uninterrupted time: an agent that frees a person from a task can be valuable even when it does not finish that task sooner.

## 7. Better models can produce more successful work and more problems to deal with

In August, **Wes McKinney**, creator of pandas and co-creator of Apache Arrow, [described his three-person team's approach to agentic engineering](https://wesmckinney.com/blog/agentic-engineering-aug-2026/). The team was handling hundreds of changes per week, using tools for tracking work, coordinating agents, refining designs, and reviewing results. It retained human involvement in major engineering decisions.

The reported results were not independently audited; the team used substantial AI resources and infrastructure. A small team is not necessarily low-cost. The contrast with Bustikiller is the difference between running many agents and absorbing their output.

If a developer has an hour to review changes that each require ten minutes, producing sixty instead of six does not increase that capacity. Actual review costs vary, and automated verification or better task selection can reduce them. The capacity of one stage cannot be inferred from the speed of another.

There is a further implication. **Even a substantial improvement in AI reliability can be accompanied by an increase in the number of failures.**

| Hypothetical condition | Tasks attempted | Success rate | Successful tasks | Failed tasks |
|---|---:|---:|---:|---:|
| Original agent | 100 | 80% | 80 | 20 |
| Improved agent, same workload | 100 | 90% | 90 | 10 |
| Improved agent, expanded workload | 300 | 90% | 270 | 30 |

At a fixed workload, expected failures are halved. If the improvement encourages three times as many attempts, expected failures rise from 20 to 30, while successes increase more than threefold.

These are illustrative figures, not measured failure rates. Human rework may still decrease if each failure becomes cheaper or is recovered automatically. Successful changes may also need review. Better AI can therefore coexist with higher throughput and higher total review or repair costs, or it can reduce the original workload. The evidence does not establish how much of the observed variation this mechanism explains.

## 8. What happens when AI takes away all the easy work?

What if AI generates no bad output and requires no additional supervision?

In October, **Adam Tornhill**, founder of CodeScene, described his ten-person team's transition toward agentic coding in [Tales of an Old Programmer in a Changing Software Field](https://adamtornhill.substack.com/p/tales-of-an-old-programmer-in-a-changing). He estimated that work was progressing two to three times as quickly, yet sustained sessions of agent-assisted development were exhausting.

Previously, implementing a decision created a natural interval before the next difficult decision. With agents carrying out implementations rapidly, the next demanding question could arrive almost immediately.

In a [follow-up article six days later](https://adamtornhill.substack.com/p/scaling-agentic-coding-as-if-people), Tornhill described limiting himself to one concentration-intensive task at a time, delegating less demanding work to other agents. Neither his speed estimate nor the effectiveness of this arrangement has been independently measured.

Samuel Oladipupo had already described a similar phenomenon in a [September article](https://hackernoon.com/ai-didnt-make-developer-work-easier-it-removed-the-easy-parts): familiar implementation work could provide periods of comparatively low mental demand between difficult problems.

Willison had [described exhaustion from running several agents](https://simonwillison.net/2026/Apr/2/lennys-podcast/) in April; in November he described the disappearance of easy work itself. These are observations by the same person, not independent replications.

### A perfectly successful automation can change the intensity of the job

Imagine an eight-hour workday divided equally between routine work and demanding problem-solving. AI can remove routine work without defects or supervision. The difficult work remains equally difficult.

| Hypothetical workday | Routine work | Demanding work | Free time | Demanding share of human work |
|---|---:|---:|---:|---:|
| Before automation | 4 h | 4 h | 0 h | 50% |
| Automate routine work and stop earlier | 0 h | 4 h | 4 h | 100% |
| Automate routine work and add demanding work | 0 h | 8 h | 0 h | 100% |
| Automate half of both kinds of work | 2 h | 2 h | 4 h | 50% |

In the second scenario, labor is halved, but every remaining hour is demanding. Four genuinely free hours may still be an enormous benefit. In the third, demanding work doubles without increasing the working day. In the fourth, labor falls while the mix of work stays the same. The differences arise from which tasks disappear and what happens to the saved time, not from AI reliability.

Three separate mechanisms can therefore change the average intensity of human work:

- Some kinds of work disappear more rapidly than others, changing the composition of the job.
- The remaining tasks themselves become easier with AI assistance, or more demanding because of changing requirements.
- New work appears, including additional development, supervision, verification, and rework.

The first mechanism can operate without the other two. It is a consequence of successful, selective automation, not necessarily a consequence of deficient AI.

### Four difficult hours in succession are not the same as four difficult hours distributed throughout the day

Routine work is not equivalent to actual rest, and people find different activities relaxing. The accounts do not measure its restorative value or the effect of its removal on fatigue and errors. They do identify a form of pacing that measures of software output miss.

Accenture's 2026 report [Work that matters](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q1/Accenture-Future-of-Work-Report.pdf) modeled cognitive intensity across 830 occupations and estimated increases in the demands of residual human work in more than 60% of them. It did not measure individual fatigue longitudinally or establish prevalence among developers.

Conversely, most respondents in Wu's survey reported lower mental effort for their tasks. AI may also make difficult work easier, and some people prefer complex problems to repetitive implementation.

The evidence reviewed here does not isolate the removal of easier tasks in a longitudinal study of modern agent-assisted work while measuring recovery and performance. Its magnitude and prevalence remain open questions. The solution need not be preserving unnecessary work: actual free time, opportunities to recover, and better support for difficult tasks may be more valuable.

**Reducing the amount of human labor and making the remaining human labor sustainable are different problems.** Better models alone do not guarantee that both will be solved.

## 9. What happens to the time that AI saves?

In May, [METR's analysis of task substitution and uplift](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/) examined how AI changes the tasks people choose. Measuring a fixed set of old tasks misses the value of newly feasible work.

A developer saving three hours might finish work earlier, investigate a longstanding problem, learn a new system, or begin another project. An employer might instead use those hours to increase the developer's expected output. These are different consequences of the same technical improvement.

LeadDev's [Engineering Team Performance Report 2026](https://leaddev.com/wp-content/uploads/2026/10/ENGINEERING_TEAM_PERFORMANCE_REPORT_FINAL.pdf), based on 384 valid responses collected between August 17 and September 14, offers some insight into the redistribution of work.

| Reported biggest bottleneck | Respondents |
|---|---:|
| Code review and verification | 52% |
| Product specifications and requirements | 22% |
| Writing code | 7% |
| No bottleneck | 4% |

These are selected categories, not the full distribution. A separate question found that respondents were spending more weekly time on new features (46%), existing code quality improvements (32%), testing and quality assurance (28%), and documentation (26%).

The sample favored managers and large organizations. The figures are self-reports, not time logs, and the overlap between questions is unknown. Review bottlenecks do not imply that all of a developer's time has shifted to review.

Nor should every difficulty be attributed to AI. In the [2026 Stack Overflow survey](https://survey.stackoverflow.co/2026/work/data), approximately 69% of those who identified unclear requirements as a source of difficulty and answered a follow-up question said AI had not contributed to that particular difficulty. The corresponding figure for inefficient processes and coordination was similar. These are conditional perceptions of causes, not a causal study excluding indirect effects.

Accelerating one stage can expose pre-existing problems in another. New work may also be valuable, but more activity is not itself evidence of more value.

## 10. The boundary of delegation is changing within the same year

In October, **Chris Wellons**, developer of w64devkit, [described replacing the static site generator he had used for 15 years](https://nullprogram.com/blog/2026/10/04/).

He spent approximately 20 minutes preparing requirements, two hours on AI-assisted implementation, and another two hours reviewing the result. He compared its output with that of the previous generator, used the replacement to generate his website, and made subsequent corrections. The new program required no external dependencies. He distinguished the quality achieved with newer models from his earlier experiences in 2026.

His estimate that manual development would have taken weeks is not a measured comparison. But a real tool replaced part of his own software infrastructure: a well-defined task with an established reference for checking the result.

Evidence of increased throughput also exists at an organizational level. A [July study by Murphy-Hill, Butler, and Savelieva](https://arxiv.org/html/2607.01418v1) analyzed Microsoft's early-2026 rollout of Claude Code and GitHub Copilot CLI. The authors estimated an increase of about 24% in daily merged pull requests per adopter relative to a modeled counterfactual over a 115-day post-adoption window (95% credible interval: +14.5% to +33.7%).

This positive result concerns accepted changes. The non-randomized study does not establish their value, long-term quality, or associated labor savings.

At a different scale, [OpenAI's November report on research acceleration](https://openai.com/index/research-acceleration-jagged-frontier/) described changes in estimated autonomous task success between March and October:

| Estimated human task duration | March | October |
|---|---:|---:|
| 2–4 hours | 23% | 46% |
| 4–8 hours | 13% | 35% |

These are internal estimates for research tasks, not controlled comparisons of identical assignments. Models, tools, tasks, and resources changed. Median daily usage per researcher in October was equivalent to $2,400 at API list prices, not necessarily actual expenditure. The point is not that individuals can reproduce the environment, but that the boundary of autonomy moved even within 2026.

At the same time, Willison's account of the disappearance of easy work was recorded in November. Tornhill's was published in October. Their experiences cannot be explained away simply as the product of early, inadequate models. The problem can arise in part because automation becomes more capable.

## 11. Producing software and preserving the ability to work on it

Software development traditionally produces at least two things: software and some of the knowledge needed to work on that software later.

Implementing a feature can reveal undocumented assumptions and interactions between components. An agent can produce a good result without the developer acquiring that knowledge. This may matter little for a disposable utility and greatly for a system requiring repeated modification.

This issue is not new. [Margaret-Anne Storey's June discussion of technical, cognitive, and intent debt](https://doi.org/10.1145/3807966) and [Tavantzis and colleagues' October study of practitioners' accounts of cognitive debt](https://arxiv.org/html/2610.37888v1) distinguish properties of software itself from gaps in the understanding required to work on it. These publications offer conceptual grounding, not a measured rate of knowledge loss among late-2026 agent users.

Three questions need to be distinguished: whether the software is good today, whether the developer understands it today, and whether someone can obtain and apply the necessary knowledge when an unexpected problem arises tomorrow.

Tests, design records, tools, and other people can make relevant knowledge recoverable. AI can help develop understanding, and manually writing code does not guarantee it. What matters is whether the capacity to intervene exists when needed and what it costs to obtain.

This suggests an important feedback relationship. How work is delegated today may change how much can be delegated tomorrow. If useful knowledge and effective verification accumulate, the cost of accepting future changes can decline. If developers repeatedly have to reconstruct unfamiliar systems, the cost can rise. Sustained fatigue and limited recovery may also affect the capacity available for future decisions.

The 2026 evidence does not establish the direction or size of these long-term effects. They require tracking subsequent changes, not extrapolating from individual successful sessions.

## 12. How should the new ways of working be compared?

The evidence points to several questions that should be answered together:

| Dimension | What needs to be established |
|---|---|
| Tasks | Did AI accelerate existing work or enable new work? |
| Delegation | Which actions and decisions no longer require a human? |
| Acceptance | Is the required quality the same, and how is it established? |
| Total human labor | Has work disappeared or moved to another person or time? |
| Time and control | Can people freely use the time saved? |
| Intensity and pacing | What remains, and how continuously must demanding work be performed? |
| Future intervention | Can someone understand and change the system when required? |

This is an interpretive synthesis of the evidence, not a validated causal model or a claim that all these distinctions are new.

Compare the human work required for acceptable results: requirements, direction, review, correction, integration, and subsequent consequences. Include unsuccessful attempts. Account separately for compute, setup and maintenance, and time during which people cannot freely do something else.

Then establish whether the results actually meet comparable quality standards. Applying the same criteria is not evidence that both approaches satisfied them. Nor is the absence of a statistically significant difference proof of equivalent quality.

Compare against the actual human workflow, including its errors and costs. Removing labor at comparable quality and enabling previously unaffordable work are distinct, legitimate benefits.

Measure the composition and sequence of remaining work as well. Total hours conceal differences in opportunities to recover; fatigue alone cannot establish which tasks or changes caused it.

## Conclusion

By late 2026, developers were organizing their work in strikingly different ways. Some managed multiple agents, some delegated selectively, some stopped reading particular kinds of code, and some returned to direct development. These need not represent different stages on one path toward an optimal workflow.

The most revealing observation is not that AI sometimes creates additional work. It is that even when AI successfully eliminates work, the nature of the work that remains can change.

An easier implementation need not produce an easier working day. An increase in autonomous execution need not eliminate the need for human judgment. And an increase in software production need not give developers more control over their time.

A system that removes tedious labor, makes difficult work easier, preserves future intervention capacity, and gives people more control over their time would be an extraordinary achievement. That is a more demanding objective than maximizing the proportion of AI-generated code.

**The question is which human work is no longer necessary, which work still has to be done, what has become possible that was not possible before, and what kind of job the human has been left with.**

---

*Scope and limitations: All cited publications appeared in 2026. The main empirical evidence concerns observations from 2026; material with mixed or uncertain observation dates is used only for conceptual or methodological context. Different model generations, resource environments, and tasks are not interchangeable. Several papers are preprints. Voluntary surveys are not representative population estimates, and firsthand accounts and corporate reports are not independent quality or labor audits. Illustrative calculations are hypothetical; the proposed relationships concerning work intensity, recovery, and future intervention capacity have not been established as causal effects. Original sources are linked throughout.*