---
title: "What Do Developers Actually Do When AI Writes the Code?"
date: 2026-12-02 00:00:00 +0900
description: "What developers' working lives in 2026 reveal about delegation, verification, the disappearance of easy work, and the difference between producing more software and reducing human labor."
---

*How AI is changing the work of software development — and why getting more done, doing less work, and having an easier job are no longer necessarily the same thing.*

In an [interview recorded on November 16, 2026, and published on November 29](https://simonwillison.net/2026/Nov/29/lennys-podcast/), Simon Willison, co-creator of Django, described an unexpected consequence of becoming substantially more productive with AI.

Previously, he could spend several relatively comfortable hours tidying up tests and restructuring familiar code. Agents could now complete such work in a fraction of that time. Much of the easier decision-making could be delegated as well. The decisions left for him were increasingly the difficult ones.

Successful delegation had concentrated his attention on the hardest decisions.

That same month, **Frank Rousseau**, who develops Kitsu, a production management application for animation, games, and visual effects, [described ten months of agent-assisted development](https://blog.frankrousseau.fr/agentic-coding-on-an-open-source-project/).

His five-person company had migrated approximately 300 frontend components, added 6,500 tests, addressed longstanding problems, and dispensed with individual manual code reviews for certain changes. He reported approximately 20,000 daily users and a monthly cost of $600 for three AI subscriptions.

For both developers, extensive automation was already a reality. What happened to their working lives depended on how they organized the work around it.

Their experiences expose a distinction that the share of AI-written code cannot capture: producing more software, reducing human labor, and making the remaining job easier can move in different directions.

*AI was used extensively in researching, synthesizing, drafting, and revising this article. The analysis draws on selected firsthand accounts and research published in 2026, with an emphasis on work observed during that year.*

## Delegation extends beyond code writing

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

The voluntary survey allowed multiple responses and included both autonomous agents and other AI tools. The percentages record whether respondents delegated each activity during the preceding month, leaving the amount and outcome of that work unspecified.

[JetBrains' survey of more than 15,000 professional developers](https://blog.jetbrains.com/research/2026/08/how-much-code-do-developers-really-let-agents-write/), conducted between May and July, found that more than half reported writing less than 20% of their code without AI assistance. About one in five reported writing none without assistance. Roughly 22% said agents generated more than 80% of their code entirely.

A developer who writes every line with AI assistance can report writing no code *without assistance*. Fully generated code represents a further degree of automation. Neither figure accounts for the human work surrounding implementation.

In a separate Stack Overflow question, 34.7% of 12,039 respondents reported manually selecting files and documents to provide to AI. Others maintained personal notes or asked colleagues where information could be found. These activities, whether pre-existing or introduced by AI, take place outside the measurement of AI-generated code.

Someone who delegates a task and returns an hour later to a finished implementation is in a different situation from someone who spends that hour directing the agent through every difficulty. Both can say AI wrote all their code.

The labor required to produce acceptable software includes preparing context, making decisions, directing agents, and correcting results. A falling share of manually written code can accompany very different changes in that surrounding work.

## The task determines how much can be delegated

Developers can grant the same agent very different responsibilities across projects. Its place in the workflow depends on the consequences of failure, the available checks, and how much attention its work requires.

In February, **Mitchell Hashimoto**, creator of Vagrant, Terraform, and Ghostty, described his approach in [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey).

He learned to delegate selected investigations and implementations while working on something else, reducing interruptions from agent notifications. The benefit came partly from being able to use that time without supervising the agent continuously.

Rousseau's five-person team illustrates a different approach. The review process depends on the kind of change being made:

| Kind of change | Review practice |
|---|---|
| Small changes | Can be merged after automated CI checks pass |
| Large cleanup operations | Tests and product-level checks rather than reading every change |
| Ordinary changes | AI-assisted review |
| Critical code | Direct human review and iteration |

Continuous integration (CI) automatically builds and checks changes. For larger cleanup work, Rousseau relies partly on the product manager to check the result before release. Critical code receives direct human review. His account describes several degrees of automation within an operating business, using different forms of checking for different changes.

In [A Human in Control](https://daniel.haxx.se/blog/2026/06/10/a-human-in-control/), published in June, **Daniel Stenberg**, creator of the widely used networking tool curl, recognized that AI review can discover problems he misses while maintaining human judgment over accepted changes.

Retaining final authority leaves considerable room for automation. AI can remove a lengthy investigation while increasing the number of changes that reach the maintainer for a decision.

**Charlie Marsh**, whose company Astral develops Python tools including Ruff and uv, gave a particularly revealing account in a [February interview](https://opensource.posit.co/resources/videos/2026-02-25_more-productive-but-a-lot-less-fun-with-charlie-marsh/).

His expectations differed between a Python type checker, a product frontend, and a script intended to extract some data. A degree of unsupervised implementation he considered acceptable in one project could be detrimental in another.

His choices show how the appropriate level of involvement can vary within one developer's work. The purpose of a disposable script differs substantially from that of a product expected to support years of maintenance.

A developer writing as **Bustikiller** described [a month without AI](https://blog.bustikiller.com/2026/09/25/one-month-without-ai.html) in September.

After intensive agent use, he found himself trying to understand several concurrent changes in an unfamiliar codebase. Implementation could finish quickly while his own review and comprehension delayed completion. A testing problem discovered by a colleague contributed to his decision to return to direct development.

For him, rapid implementation had left review and comprehension as obstacles to finishing the work. His account adds a workflow that an inventory of current agent users would miss: returning to direct development after intensive use.

## Less work can still involve demanding supervision

On November 6, Wu and colleagues published [From Delegation to Action Approval](https://arxiv.org/html/2611.10058v1), a study of 203 current coding-agent users surveyed in August and September. The participants included industry developers, freelancers, and independent developers.

| Reported experience | Respondents |
|---|---:|
| Overall workload decreased with AI | 83% |
| Mental effort required for tasks decreased | 72% |
| At least five of ten supervisory activities were very or extremely mentally demanding | 63% |

Of the 203 developers, 101 — approximately half the entire sample — reported both a reduction in workload and high mental demands in at least five supervisory activities. Lower overall workload and demanding supervision occurred within the same individuals. These are self-reports from a non-random sample of current users in an exploratory preprint, rather than measurements of working hours or mental health outcomes.

The same research found that developers sometimes chose to do work themselves because they considered it faster or easier (59%), wanted to understand the problem or practice a skill (51%), or felt that explaining and correcting an agent's work would be more burdensome (38%). Respondents were reporting their reasons for the choice.

Developers were selecting which work to delegate, retaining tasks they considered faster, easier, or more useful to perform themselves. Knowing when to use direct development was part of making agent-assisted work worthwhile.

## The function of code review can move or disappear

Willison described accepting the output of familiar categories of AI work without personally reading the code in a [March interview](https://simonwillison.net/2026/Mar/14/pragmatic-summit/). Rousseau's experience shows that some changes can also reach a maintained product without individual manual review.

Developers have long depended on software they have never inspected in its entirety. Manual review is one way to establish properties needed for accepting a change. Stopping that activity can reflect several different changes to the workflow:

| What happens to the previous review? | Consequence |
|---|---|
| An adequate automated check performs its function | The manual activity may genuinely disappear |
| Another engineer checks the change | Work moves to someone else |
| The product manager checks it before release | Work moves to a later stage and possibly another person |
| A redesign removes the behavior that required checking | The original check may become unnecessary |
| The previously checked property is no longer required | The acceptance criteria have changed |

In every case, the original developer reads less code. The implications for total labor and quality differ, and several mechanisms may operate within one change.

Automated replacement and redesign can genuinely eliminate manual labor. Transfer or postponement may save total labor as well, depending on the effort required at the new stage. For a disposable script, relaxing the quality requirement can be entirely sensible; it represents a different trade-off from achieving the original standard more efficiently.

The same applies to an AI-generated financial report: moving reconciliation to another employee, automating it reliably, and simply no longer performing it are three different changes.

Following the function of the original activity reveals what happened to the work. An automated check that establishes the required property eliminates a manual task. A colleague who has to establish it later inherits that task. The distinction determines where labor savings actually occur.

## Effective control depends on permissions and visibility

Delegating authority according to the task requires an environment in which the agent's permissions can be matched to the work. Wu and colleagues analyzed variation in reported autonomy across eleven activities:

| Source of variation | Estimated share |
|---|---:|
| Differences between developers | 27.6% |
| Differences between average activity categories | 2.1% |
| Remaining variation | 70.3% |

The 95% confidence intervals for the first two estimates were 22.7–32.7% and 0.4–4.8%. The larger difference between developers is compatible with a role for personal habits and permission settings. Broad categories such as debugging also contain tasks of very different risk, so the small activity-level estimate cannot establish how closely autonomy follows the risk of individual tasks. Most variation remained unexplained.

Another finding concerns what developers actually inspect. Of the 105 participants who said they carefully reviewed most or all generated code, 64 — approximately 61% — also reported frequently approving at least one kind of agent action without adequately reviewing it.

Reviewing a final patch reveals some of the agent's work. Actions affecting the development environment, for example, may leave no trace in the proposed code. The overlap in the survey illustrates two forms of supervision that can vary within the same workflow.

Of 175 free-text responses about conditions for greater autonomy, 104 mentioned permission boundaries, observability, or recoverability. All three concern the environment in which models act, as well as the accuracy of the models themselves.

A developer who routinely approves actions without examination can grant more authority than intended. Restricting independent execution to a recoverable environment can give another developer fewer interruptions and better control over consequences. The comparison turns on whether actual permissions match the task and the developer's intentions, and whether the agent's actions can be observed and assessed. Approval counts capture little of that relationship.

## Elapsed time and human time can diverge

In February, [METR announced a change to its developer productivity experiment design](https://metr.org/blog/2026-02-24-uplift-update/). Developers working on other tasks while agents ran made time difficult to attribute, while reluctance to work without AI introduced selection concerns.

Consider a hypothetical task requiring 30 minutes of manual development. An agent takes 40 minutes to deliver an acceptable result, requiring five minutes of initial direction and five minutes of final review. The intervening 30 minutes can be used for independent work.

| Measurement | Manual development | Delegated development |
|---|---:|---:|
| Time until task A is completed | 30 min | 40 min |
| Human labor spent on task A | 30 min | 10 min |
| Time available for independent task B | 0 min | 30 min |

The agent is slower at delivering A, yet the human has spent two-thirds less time performing A. Depending on what B accomplishes, the value of everything produced may be considerably greater.

Now suppose that the agent frequently requires the developer's attention during those 30 minutes. Even if the actual interactions are brief, the developer may be unable to concentrate on B or comfortably leave the computer. Much of the waiting period has become constrained time.

Direct human work, time constrained by the need to remain available, and elapsed time until completion describe different costs of the assignment. Independent work completed during a waiting period contributes to overall output and should be counted once in the account of how the developer used that time.

Hashimoto's emphasis on uninterrupted time makes sense in this light. An agent that frees someone to do other things can be valuable even when it takes longer to finish its own assignment.

## Higher reliability can accompany more failures

In August, **Wes McKinney**, creator of pandas and co-creator of Apache Arrow, [described his three-person team's approach to agentic engineering](https://wesmckinney.com/blog/agentic-engineering-aug-2026/). The team was handling hundreds of changes per week, using tools for tracking work, coordinating agents, refining designs, and reviewing results. It retained human involvement in major engineering decisions.

McKinney reported those results from a workflow supported by substantial AI resources and infrastructure. His team had built ways to handle the output of many agents; Bustikiller had found his own review and comprehension becoming obstacles. The surrounding capacity to absorb generated work differed alongside the reported outcomes.

If a developer has an hour to review changes that each require ten minutes, the review capacity is six changes, whether agents produce six or sixty. Automated verification, better task selection, and improvements in the quality of changes could reduce the time required per review.

Increasing the volume of attempted work also changes the consequences of better model reliability. Consider an improvement from 80% to 90% success:

| Hypothetical condition | Tasks attempted | Success rate | Successful tasks | Failed tasks |
|---|---:|---:|---:|---:|
| Original agent | 100 | 80% | 80 | 20 |
| Improved agent, same workload | 100 | 90% | 90 | 10 |
| Improved agent, expanded workload | 300 | 90% | 270 | 30 |

At a fixed workload, expected failures are halved. If the improvement encourages three times as many attempts, expected failures rise from 20 to 30, while successes increase more than threefold.

The expanded workload produces more failures despite better reliability on each attempt. The resulting human effort depends on the cost of handling those failures, whether agents can recover automatically, and the review required even for successful changes. A success rate alone cannot determine that workload.

## Successful automation changes the work that remains

Work can become more demanding even when automation produces good results and requires no additional supervision. Removing routine tasks changes the composition and pace of the remaining job.

In October, **Adam Tornhill**, founder of CodeScene, described his ten-person team's transition toward agentic coding in [Tales of an Old Programmer in a Changing Software Field](https://adamtornhill.substack.com/p/tales-of-an-old-programmer-in-a-changing). He estimated that work was progressing two to three times as quickly, yet sustained sessions of agent-assisted development were exhausting.

Previously, implementing a decision created a natural interval before the next difficult decision. With agents carrying out implementations rapidly, the next demanding question could arrive almost immediately.

In a [follow-up article six days later](https://adamtornhill.substack.com/p/scaling-agentic-coding-as-if-people), Tornhill described limiting himself to one concentration-intensive task at a time while delegating less demanding work to other agents. His response was to change the pacing of his own work.

Samuel Oladipupo had already described a similar phenomenon in a [September article](https://hackernoon.com/ai-didnt-make-developer-work-easier-it-removed-the-easy-parts): familiar implementation work could provide periods of comparatively low mental demand between difficult problems.

Willison had [described exhaustion from running several agents](https://simonwillison.net/2026/Apr/2/lennys-podcast/) in April; his November account identifies another aspect of his experience, the disappearance of easy work itself.

### Less labor can leave a more demanding mix of tasks

Imagine an eight-hour workday divided equally between routine work and demanding problem-solving. AI can remove routine work without defects or supervision. The difficult work remains equally difficult.

| Hypothetical workday | Routine work | Demanding work | Free time | Demanding share of human work |
|---|---:|---:|---:|---:|
| Before automation | 4 h | 4 h | 0 h | 50% |
| Automate routine work and stop earlier | 0 h | 4 h | 4 h | 100% |
| Automate routine work and add demanding work | 0 h | 8 h | 0 h | 100% |
| Automate half of both kinds of work | 2 h | 2 h | 4 h | 50% |

In the second scenario, labor is halved and four hours become genuinely free, while every remaining working hour is demanding. In the third, demanding work doubles within the same working day. In the fourth, labor falls while the mix of work stays the same. These outcomes follow from which tasks disappear and how the saved time is used, even under equally reliable automation.

Three mechanisms can change the average intensity of human work:

- Some kinds of work disappear more rapidly than others, changing the composition of the job.
- The remaining tasks themselves become easier with AI assistance, or more demanding because of changing requirements.
- New work appears, including additional development, supervision, verification, and rework.

The first mechanism operates in the example even though the difficult tasks themselves remain unchanged and no new supervision is needed.

### The sequence of demanding work matters

Four difficult hours spread throughout the day can be a very different experience from four consecutive hours. Willison and Tornhill describe a change in pacing that measures of software output miss. How tiring that change becomes depends on the activity, the person, and the opportunities for recovery; the numerical example establishes the change in work composition.

Accenture's 2026 report [Work that matters](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q1/Accenture-Future-of-Work-Report.pdf) modeled cognitive intensity across 830 occupations and estimated increases in the demands of residual human work in more than 60% of them. Its estimates concern occupational task composition, without directly measuring individual fatigue or the prevalence of this experience among developers.

AI can also reduce the difficulty of the tasks that remain: most respondents in Wu's survey reported lower mental effort for their tasks. Some people prefer complex problems to repetitive implementation. The effect on the job depends on how much assistance reduces those demands and how the remaining work is organized. Where inadequate recovery causes strain, genuinely free time and better support for difficult tasks offer ways to make the reduced workload sustainable.

## Organizations decide how saved time is used

In May, [METR's analysis of task substitution and uplift](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/) examined how AI changes the tasks people choose. Measuring a fixed set of old tasks misses the value of newly feasible work.

A developer saving three hours might finish work earlier, investigate a longstanding problem, learn a new system, or begin another project. An employer might instead use those hours to increase the developer's expected output. These are different consequences of the same technical improvement.

LeadDev's [Engineering Team Performance Report 2026](https://leaddev.com/wp-content/uploads/2026/10/ENGINEERING_TEAM_PERFORMANCE_REPORT_FINAL.pdf), based on 384 valid responses collected between August 17 and September 14, offers some insight into the redistribution of work.

| Reported biggest bottleneck | Respondents |
|---|---:|
| Code review and verification | 52% |
| Product specifications and requirements | 22% |
| Writing code | 7% |
| No bottleneck | 4% |

The table shows selected responses. A separate question found that respondents were spending more weekly time on new features (46%), existing code quality improvements (32%), testing and quality assurance (28%), and documentation (26%).

The sample favored managers and large organizations, and both questions elicited perceptions of work. The percentages describe reported bottlenecks and changes in activity; they do not allocate measured working hours, and the overlap between responses is unknown.

Many of these difficulties also predate AI adoption. In the [2026 Stack Overflow survey](https://survey.stackoverflow.co/2026/work/data), approximately 69% of those who identified unclear requirements as a source of difficulty and answered a follow-up question said AI had not contributed to that particular difficulty. The corresponding figure for inefficient processes and coordination was similar. Respondents were attributing the difficulties they experienced, rather than estimating AI's direct and indirect causal effects.

Accelerating one stage can expose pre-existing problems in another. How the time saved is spent determines much of the benefit, whether that means solving more valuable problems, improving quality, or giving people more time away from work.

## Newer models change the feasible division of work

In October, **Chris Wellons**, developer of w64devkit, [described replacing the static site generator he had used for 15 years](https://nullprogram.com/blog/2026/10/04/).

He spent approximately 20 minutes preparing requirements, two hours on AI-assisted implementation, and another two hours reviewing the result. He compared its output with that of the previous generator, used the replacement to generate his website, and made subsequent corrections. The new program required no external dependencies. He distinguished the quality achieved with newer models from his earlier experiences in 2026.

Wellons estimated that manual development would have taken weeks. The tangible result was a replacement for part of his own software infrastructure, produced in a matter of hours on a well-defined task with an established reference for checking it.

Evidence of increased throughput also exists at an organizational level. A [July study by Murphy-Hill, Butler, and Savelieva](https://arxiv.org/html/2607.01418v1) analyzed Microsoft's early-2026 rollout of Claude Code and GitHub Copilot CLI. The authors estimated an increase of about 24% in daily merged pull requests per adopter relative to a modeled counterfactual over a 115-day post-adoption window (95% credible interval: +14.5% to +33.7%).

The measured gain in this non-randomized study was the throughput of accepted changes. Their long-term quality, value, and associated human labor were outside that outcome measure.

At a different scale, [OpenAI's November report on research acceleration](https://openai.com/index/research-acceleration-jagged-frontier/) described changes in estimated autonomous task success between March and October:

| Estimated human task duration | March | October |
|---|---:|---:|
| 2–4 hours | 23% | 46% |
| 4–8 hours | 13% | 35% |

The internal estimates span different research tasks, models, tools, and resource levels. Median daily usage per researcher in October was equivalent to $2,400 at API list prices, a valuation distinct from actual expenditure. Within this particular environment, the boundary of autonomy shifted considerably during 2026.

Willison's November account and Tornhill's October account belong to this same period of expanding capability. Their concern about the disappearance of easy work arose while agents were becoming more useful. Taking over more implementation changes the decisions and demands left to the developer.

## Delegation changes the capacity for future intervention

Software development traditionally produces at least two things: software and some of the knowledge needed to work on that software later.

Implementing a feature can reveal undocumented assumptions and interactions between components. An agent can produce a good result while leaving the developer unfamiliar with those details. This may matter little for a disposable utility and greatly for a system requiring repeated modification.

[Margaret-Anne Storey's June discussion of technical, cognitive, and intent debt](https://doi.org/10.1145/3807966) and [Tavantzis and colleagues' October study of practitioners' accounts of cognitive debt](https://arxiv.org/html/2610.37888v1) distinguish properties of software from gaps in the understanding required to work on it. The conceptual discussion and practitioners' accounts identify a cost that code-quality measures alone can miss: obtaining the knowledge needed to intervene later.

The relevant questions concern the software's current quality, the developer's current understanding, and the ability to obtain and apply the necessary knowledge when an unexpected problem arises tomorrow.

Tests, design records, tools, and other people can make relevant knowledge recoverable. AI can help develop understanding, just as manual implementation can leave gaps in it. What matters is whether the capacity to intervene exists when needed and what it costs to obtain.

This suggests an important feedback relationship. How work is delegated today may change how much can be delegated tomorrow. If useful knowledge and effective verification accumulate, the cost of accepting future changes can decline. If developers repeatedly have to reconstruct unfamiliar systems, the cost can rise. Sustained fatigue and limited recovery may also affect the capacity available for future decisions.

## Comparing workflows at comparable quality

Comparing workflows requires following the work from the initial assignment through acceptance and later intervention. Several dimensions affect the result:

| Dimension | What needs to be established |
|---|---|
| Tasks | Did AI accelerate existing work or enable new work? |
| Delegation | Which actions and decisions no longer require a human? |
| Acceptance | Is the required quality the same, and how is it established? |
| Total human labor | Has work disappeared or moved to another person or time? |
| Time and control | Can people freely use the time saved? |
| Intensity and pacing | What remains, and how continuously must demanding work be performed? |
| Future intervention | Can someone understand and change the system when required? |

A comparison of total human labor includes requirements, direction, review, correction, integration, unsuccessful attempts, and subsequent consequences under both workflows. Compute, setup and maintenance, and time constrained by the need to remain available also belong in the account. The human baseline includes its own errors and costs.

Comparable quality has to be established from the results achieved under each approach. Where a statistical claim of equivalence is made, the comparison must be designed to support it. Reducing labor at an established quality standard and enabling previously unaffordable work are distinct benefits, and each can justify automation.

The composition and sequence of remaining tasks explain what total hours leave hidden. Four hours of uninterrupted difficult decisions impose different demands from four hours interspersed with easier work. Assessing fatigue requires following those activities and the opportunities for recovery.

## Conclusion

By late 2026, developers were delegating implementation, investigation, review, and some decisions about design. Their remaining work depended on the responsibilities they retained and the process used to accept the agent's output. Some reclaimed uninterrupted time; others encountered review bottlenecks or returned to direct development.

Successful automation also changes the job after defects and supervision have been accounted for. Removing routine implementation can leave a shorter working day, a larger workload, or a more concentrated sequence of difficult decisions. Model improvements determine more of what can be delegated. Developers and organizations determine much of what fills the time released.

The benefit is clearest when acceptable software requires less human effort, newly feasible projects serve useful purposes, and people retain the knowledge and recovery needed to continue the work. Those outcomes give a fuller account of progress than the proportion of code generated by an agent.
