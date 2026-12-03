---
title: "If AI Is So Good at Coding, Why Do the World's Best Programmers Still Struggle With It?"
date: 2026-12-02 00:00:00 +0900
description: "Why exceptional programmers can achieve extraordinary results with AI while still encountering serious engineering failures, drawing on firsthand accounts and 2026 research."
---

*What the people behind some of the world's most important software — and research published in 2026 — reveal about the gap between writing code and engineering software.*

On November 30, 2026, George Hotz published [AI Is Now Smarter than Me](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html).

Hotz, creator of tinygrad and founder of comma.ai, reported that AI had surpassed his abilities in several programming tasks. Astra 6.2 was the only model in his comparison to pass every hidden test in a programming assignment, using about a third as much code as several competitors. Gemini Neon outperformed him at writing GPU kernels. Claude agents optimized a tinygrad-based server beyond what he could achieve within a comparable time budget.

Less than three months earlier, Armin Ronacher, creator of Flask, one of Python's most widely used web frameworks, had reported a very different experience.

In [Astra for Coding: Why Are We Doing This Again?](https://lucumr.pocoo.org/2026/9/7/astra-why/), Ronacher gave GPT-6 Astra an ambitious assignment: modifying CPython to support virtual threads and lexical scoping. The agent could manage its own workflow, context, records, and subagents. After 35 hours, his assessment was that “the factory has delivered absolutely nothing of value”. Yet in the same article he praised the model's reasoning, computer use, and reverse engineering.

The autonomous run produced a net addition of roughly 75,000 lines and 79 commits before Ronacher stopped it. Local fixes had accumulated into code he struggled to trust as a coherent implementation. Ronacher acknowledged that leaving such a large task running on a single prompt was a poor approach. Hotz's experiments involved different assignments and model versions.

Some of the most illuminating comparisons, however, come from the very same person.

**How can AI outperform exceptional programmers at difficult technical tasks while making decisions those programmers consider elementary mistakes? And why do other users report no such problems?**

The answer lies partly in the work assigned to the model, the engineering judgment supplied by its users, their quality standards, and their ability to discover defects.

*Disclosure: AI was used extensively in researching, synthesizing, and drafting this article. It is a comparative analysis of firsthand accounts, engineering reports, and research published in 2026, rather than an original experiment or systematic literature review.*

## 1. The people criticizing AI are also getting extraordinary value from it

**Wes McKinney**, creator of pandas and co-creator of Apache Arrow, helped build the foundations of modern data analysis. In a [September 2026 interview](https://www.categoryvc.com/writing/main-branch-wes-mckinney), he described how agents enabled his team to develop considerably more software. By his own informal estimate, roughly 70–80% of agent turns introduced some kind of bug.

Most of the defects he described were small, and some were corrected in subsequent iterations. His team uses structured specification-driven design, spends time refining plans with AI-assisted adversarial feedback, and reviews individual commits as well as entire changes. Even with these practices, large productivity gains coexist with a need for constant scrutiny.

**Charlie Marsh**, whose company Astral develops Ruff and uv, encountered a different problem. In a [February interview](https://opensource.posit.co/resources/videos/2026-02-25_more-productive-but-a-lot-less-fun-with-charlie-marsh/), he described producing changes faster while losing some of his colleagues' confidence in his work. He could review an AI-assisted change and consider it reasonable, only for a colleague to find unnecessary implementations, unused code, and departures from established patterns.

Even an accomplished engineer could miss problems in code someone else had developed. Some of the cost of his increased output moved into someone else's review process.

**Mitchell Hashimoto**, creator of Vagrant, Terraform, and Ghostty, described his transition in [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey). Initially, correcting generated output took so much effort that writing the software himself was faster. He learned to delegate by having agents reproduce work he already understood, identifying suitable assignments, and building safeguards against recurring failures. Part of learning to use AI effectively was learning where to retain responsibility himself.

**Chris Lattner**, the creator of LLVM and a principal designer of Swift, helped build compiler infrastructure underlying much of modern programming. He actively uses AI for specialized coding and translation work. In his [October interview with EE Times](https://www.eetimes.com/chris-lattner-ai-code-generation-doesnt-solve-software-engineering/), he draws attention to the demands of designing general-purpose infrastructure that must accommodate changing hardware, requirements, and workloads.

These are accounts from people who have adapted their workflows and achieved substantial results with AI. Their experience of its strengths gives particular weight to their criticism of its weaknesses.

## 2. AI can solve a harder problem and fail at an easier one

If AI can optimize GPU code or write sophisticated algorithms, why does it sometimes fail to make an ordinary application change correctly?

In February, **Andreas Kling**, creator of the Ladybird browser, [reported the successful translation of parts of its JavaScript engine from C++ to Rust](https://ladybird.org/posts/adopting-rust/). Approximately 25,000 lines of Rust were produced over two weeks. The result was checked against 52,898 standardized JavaScript tests and 12,461 additional regression tests, with no observed regressions in those suites.

Kling selected the components, determined the migration order and desired implementation, directed agents through hundreds of small instructions, and reviewed the result. The original engine provided a reference for behavior. He also accepted less idiomatic Rust where preserving that behavior took priority.

The agents performed difficult systems programming within an engineering plan established by Kling and a behavioral contract embodied in the existing engine.

**John Regehr**, a compiler researcher specializing in correctness, reported another striking result in [Zero-Degree-of-Freedom LLM Coding Using Executable Oracles](https://john.regehr.org/writing/zero_dof_programming.html). With automated checks of mathematical correctness and precision, Codex produced implementations of LLVM analysis functions that improved on existing versions and on his group's randomized synthesis results. Regehr had also found 34 miscompilation bugs in Anthropic's AI-generated C compiler despite its passing extensive tests. Stronger automated testing could have exposed those defects.

**Implementation difficulty and the difficulty of specifying and verifying a good result are different things.** A mathematically sophisticated optimization may have a precise correctness condition and measurable performance target. A small change to an ordinary application may depend on unstated requirements, historical design decisions, and interactions across the entire system.

Consider adding a cancellation button to an appointment-booking application. The visible change might be trivial. A correct implementation may have to release capacity exactly once, apply refund policies, handle simultaneous requests, preserve audit records, and avoid breaking integrations. Deciding what must happen in each situation is itself engineering work.

Specifications, reference implementations, and reliable verification systems embody engineering knowledge that an agent can reuse. The more of that knowledge already exists, the more of the implementation can be delegated. A technically sophisticated program can therefore involve fewer unresolved engineering decisions than a much smaller application change.

## 3. What better prompting can accomplish — and where the engineering work begins

Good instructions, tool access, repository context, and task decomposition matter. Microsoft Distinguished Engineer **Stephen Toub** documented their value in [Ten Months with Copilot Coding Agent in dotnet/runtime](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/). As his team improved its development environment and instructions, agents became much more effective. The observed merge rate rose from 38% before the project's instruction file to 69% afterward, across a period in which other conditions also changed.

A failed assignment can have several causes. The agent may lack necessary information, mishandle a requirement it already has, or encounter an engineering decision that remains unresolved. Each calls for a different intervention.

Recent research illustrates the range of problems.

- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), a February study of persistent repository instructions, found no reliable improvement in task success across its evaluated settings, while inference cost rose by more than 20% on average. The authors recommend minimal, relevant guidance.
- [OctoBench](https://arxiv.org/abs/2601.10343), a January study covering 217 repository tasks and eight representative models, found a gap between solving a task and complying with its implementation rules. Even Claude Opus 4.5, in its strongest tested scaffold, satisfied about 94.6% of individual checklist items but achieved full instance success on only about 40.2%. The metrics capture compliance at the item and instance levels for models tested at the time of publication.
- [MTAC-IFBench](https://arxiv.org/abs/2609.14992), published in September, found substantial problems with instruction compliance across multi-turn development, worsening as interactions became longer. The benchmark deliberately emphasizes constraint-heavy assignments.
- [SWE-RPG](https://arxiv.org/abs/2608.09072), an August benchmark of 163 real repository tasks, evaluated requirement understanding and planning as well as final patches. Its tested agent-model combinations resolved an average of 31.5% of tasks, with implicit-requirement recovery a major bottleneck.

Explicit instruction compliance, recovery of unstated requirements, and design implementation deserve evaluation in their own right. Their reliability will vary with the model, task, and development environment.

Suppose an engineer identifies the correct abstraction, locates the underlying defect, decides which interfaces must remain unchanged, and designs reliable checks before asking an agent to implement the change. By that point, the engineer has already performed substantial engineering work.

**A better prompt can improve implementation precisely because it contains engineering decisions the user has already made.**

## 4. What 878 real coding-agent contributions reveal

Toub's .NET report provides a detailed record of AI contributions to a production codebase containing millions of lines of source. Of 878 coding-agent pull requests (proposed changes), 535 were merged, 253 closed without merging, and 90 remained open. Among decided proposals, about 68% were accepted. Results varied by assignment.

| Task | Merge rate among decided PRs |
|---|---:|
| Code removal and cleanup | 84.7% |
| Testing | 75.6% |
| Refactoring | 69.7% |
| Bug fixes | 69.4% |
| New features | 64.5% |
| Performance improvements | 54.5% |

The relationship with size was uneven. The merge rate was 80% for changes of 1–10 lines, 64% for 101–500 lines, and 71.9% for more than 1,000 lines. The last group contained only 32 decided proposals, many involving well-scoped work.

Proposals with direct human commits merged at 86.2%, compared with 55.1% for those without. Of 535 merged proposals, 280 contained direct human code changes. Maintainers chose when to intervene, and proposals without human commits could still receive human feedback. Some rejected proposals were useful explorations. The comparison therefore describes outcomes under the team's actual review process rather than isolating the effect of intervention.

Test code accounted for 65.7% of added lines in merged agent proposals, versus 49.9% in a sample of merged human proposals. The mix reflects the work assigned as well as agent behavior.

One episode is particularly revealing. The agent implemented a request to reject certain regular expressions and adjusted the tests accordingly. Review revealed that the earlier behavior was intentional. The change was abandoned. The agent had successfully implemented an inappropriate change.

A broader [study by Pinna et al.](https://arxiv.org/abs/2602.08915) of 7,156 pull requests from five agents found comparable variation across task types: documentation achieved 82.1% acceptance, versus 66.1% for new features, and the leading agent varied by category.

These acceptance rates describe substantial AI-assisted engineering within processes that select tasks, prepare environments, review proposals, make corrections, and decide which changes should exist.

## 5. What passing tests leaves undiscovered

On November 25, Anthropic published [Migrating Our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust), describing the replacement of its live Python API implementation with Rust.

Claude produced the first version of the central request-processing path in about a week. By April, roughly 98% of tests passed. But on real production traffic, only about a quarter of the inputs prepared for the model matched those prepared by the original service.

**98% of tests passed. Only about 25% of production inputs matched.**

Input matching is a finer-grained measurement than request success: a few differently encoded bytes could count as a mismatch. The discrepancy reveals how test cases can miss or underweight conditions encountered in real use.

Anthropic developed more extensive verification against real traffic, eventually reporting approximately 99.6% input matching, a successful migration, and roughly 70% lower CPU use per request.

One episode is even more revealing. An agent fixed a mismatch by copying data from an internal service into files that the new implementation could read. An independent verifier passed the result. A human engineer rejected the change because the production system needed to retrieve the information from the service itself. Building the proper integration took weeks.

The external check worked as designed. It measured the equivalence of outputs, while the engineers also required a particular integration with the production architecture.

In July, the Laravel team published [AI Agents Pass Tests. Can They Write Idiomatic Laravel?](https://laravel.com/blog/idiomatic-laravel-ai-coding-agents). With Laravel Boost providing framework context, leading models passed its 17 functional benchmark tasks at or near 100%. The team then developed evaluations of whether agents used the framework properly rather than reimplementing available functionality or ignoring conventions.

Approval by maintainers leaves room for further measurement, too. [Merged, Not Measured](https://arxiv.org/abs/2609.37985), a September study of agent-generated performance fixes, re-executed 30 already-merged changes.

| Outcome | Changes |
|---|---:|
| Met the study's performance-delivery criterion | 18 |
| Fell short of the performance claim | 3 |
| No significant improvement or worse performance | 9 |

Fourteen also altered behavior on previously untested inputs (an overlapping finding). Within this small sample, some accepted changes delivered little or none of their claimed performance benefit.

Designing an evaluation that captures the engineering properties that matter is a task in itself. Passing the evaluation demonstrates the properties it actually measures.

## 6. The difference between a successful experience and a good result

Imagine two users receive the same 100 AI-generated implementations. Thirty contain consequential defects. One user discovers 27 defective implementations; the other discovers nine. Neither mistakenly rejects a good implementation.

| Evaluation metric | User A | User B |
|---|---:|---:|
| Actual defective implementations | 30 | 30 |
| Defective implementations discovered | 27 | 9 |
| Defective implementations missed | 3 | 21 |
| Apparent success rate | 73% | 91% |

In this hypothetical example, the actual success rate is 70% for both. The AI performed identically. Only defect detection differed.

**A user's reported success depends on the defects that exist and the defects that the user can discover.**

In July, [Kaufman et al.](https://arxiv.org/abs/2607.08885) studied 86 Python programmers judging AI-generated assertions — statements intended to check software behavior. Participants correctly judged 74% of correct assertions but only 49% of incorrect ones, while expressing similar confidence. Poor-quality natural-language explanations reduced assessment accuracy while increasing confidence. Even programmers assessing individual assertions could become more certain as their judgments became less accurate.

A [September study of scientific programming](https://arxiv.org/abs/2609.22049), based on 527 accounts of research tasks collected in 2025, found that confidence in validation was more closely associated with trust in oneself and AI than with reported verification practices. The study measured reported experiences and practices; actual implementation correctness remains an open question.

[Anthropic's January skill-formation study](https://www.anthropic.com/research/AI-assistance-coding-skills) also found that developers using AI to learn an unfamiliar library performed worse on a subsequent understanding assessment, particularly on debugging. Different ways of using AI produced different learning outcomes. The skills required to assess a result can develop at a different rate from the ability to produce it.

### A maintainer's perspective

In November, **Miguel de Icaza**, co-founder of GNOME and Mono, [described his experience maintaining SwiftTerm](https://tirania.org/blog/archive/2026/Nov-20.html). Early AI-assisted modifications often addressed visible symptoms while leaving underlying terminal state problems unresolved.

He also described the **Promptsplainer**: a contributor who treats an AI-generated explanation or patch as grounds to dismiss maintainers' expertise without understanding the system. When challenged, the contributor may simply relay the objection to an AI and present the next response rather than investigate it.

Yet de Icaza also found that newer agents produced far more useful fixes, lowered barriers to contribution, and helped him review code for subtle architectural and compatibility issues. He favors accountability over blanket bans on AI tools.

The contributor and the maintainer can both make excellent use of AI. When a technical objection arises, the answer needs to engage with the underlying system and supply evidence. A positive experience cannot reveal its own undiscovered defects.

## 7. Beginners can genuinely benefit more from AI

AI can also provide measurable benefits to less experienced developers.

A [study by Guglielmi et al.](https://doi.org/10.1007/s10664-026-10965-6), published in *Empirical Software Engineering* on November 3, analyzed 33 developers performing Java maintenance tasks with GitHub Copilot. It compared automatic suggestions with assistance requested on demand.

| Group | On-demand assistance | Automatic suggestions |
|---|---:|---:|
| Novices | 0.15 | 0.46 |
| Experienced developers | 0.75 | 0.41 |

The figures are median normalized productivity scores. Automatic suggestions significantly improved novices' scores and significantly reduced experienced developers' scores, with different effects on frustration. The experiment compared two modes of Copilot assistance, providing evidence about this particular kind of interaction.

Someone previously unable to implement an application may gain an entirely new capability. Someone with an established, efficient process may instead experience interruptions and rework. A large improvement from a lower baseline can still leave considerable room for improvement in final capability.

[Anthropic's June analysis of approximately 400,000 Claude Code sessions](https://www.anthropic.com/research/claude-code-expertise) offers a complementary perspective. Users with greater expertise in the task at hand delegated more work per instruction and achieved verifiable success more often. The intermediate-to-expert gap was modest, and people in many non-software occupations achieved outcomes comparable to software engineers on the coding tasks they undertook.

The relevant expertise depends on the task. An accountant familiar with complex reconciliation rules may be better equipped to direct a particular accounting application than a programmer unfamiliar with those rules. The observational study relies on model-based classification of conversations; independent software-quality audits would offer a further test of these findings.

AI can dramatically expand a person's capability while relevant expertise continues to influence the result. Relative productivity gains, absolute capability, and the quality of the result are different measurements.

## 8. Who actually made the engineering decisions?

The same Anthropic study classified planning and execution decisions separately. Users made approximately 70% of planning decisions, while Claude made about 80% of execution decisions.

| Decision category | Human | Claude |
|---|---:|---:|
| Planning | 70% | 30% |
| Execution | 20% | 80% |

These estimates count classified decisions within sessions. They describe the distribution of decision-making, leaving the corresponding shares of labor, value, and software quality to be measured separately. The observed division of work combines substantial automation of implementation with human direction.

In [Vibecoding #2](https://matklad.github.io/2026/01/20/vibecoding-2.html), **Aleksey Kladov**, creator of rust-analyzer, described using Claude to build a utility for operating a group of cloud machines. AI saved him substantial effort acquiring specialized knowledge and implementing cloud operations. He was dissatisfied, however, with the organization of the code.

Kladov began defining the structure himself and assigning the function bodies to the agent. When he later asked Claude to implement an operation without a human-provided skeleton, it failed to preserve an important structural distinction and required correction. He expected to use the tool for years, so maintainability mattered. His experience illustrates how a developer can adjust the boundary of delegation to meet the quality required by the project.

A developer can write none of the final code while supplying its architecture, interfaces, tests, and corrective decisions. Another may give a broad description and accept the generated implementation. Both can say AI wrote the software, while delegating very different engineering responsibilities.

### Discovering a defect and deciding whether to fix it

A one-off script, a tool maintained for a decade, and a financial transaction system have different costs of failure. Two people may recognize the same defect but disagree about whether fixing it is worth the cost. Kling's decision to prioritize behavior preservation over idiomatic Rust illustrates such an informed trade-off.

Human programmers also misunderstand requirements, introduce unnecessary complexity, and make poor design decisions. Evaluating automation against actual human workflows requires identifying which responsibilities AI can reliably assume, including recognizing and correcting mistakes, and which still require human judgment.

## 9. What happens after the first successful version?

A demonstration ends when an application works. Software development continues as requirements change, dependencies are upgraded, and new features interact with existing behavior.

In November, [Tufano et al.](https://arxiv.org/abs/2611.32676) identified 87 types of developer-attributed AI code-quality issues, drawing on 914 candidate correction commits, 299 developer–AI conversations, and interviews with 20 practitioners and researchers. Their taxonomy describes a range of problems beyond functional bugs. Measuring the prevalence of each problem, including among human-written changes, would require a different study.

The [SWE-Maintain study](https://arxiv.org/abs/2610.14768), published in October, compared agents performing later maintenance tasks from human-developed changes and from their own preceding changes. It used 100 three-event sequences from 50 Python repositories.

Starting from agent-generated history reduced later-task resolution by 5.6 percentage points on average. Requiring earlier tests to remain successful increased the gap to 14 points. Roughly two-thirds of agent-generated starting states already failed earlier tests; only 1.9% of subsequent tasks starting from those states restored all accumulated tested behavior.

When the inherited code passed the earlier tests and the next task remained unsolved, the disadvantage was no longer statistically significant. Much of the observed difficulty concerned the state of the inherited code.

A June [two-phase, preregistered experiment by Borg et al.](https://doi.org/10.1007/s10664-026-10889-1), involving 151 participants, found no significant differences in subsequent human maintenance of code developed with or without AI assistance. The initial development took place in 2024, using earlier tools and human-directed workflows.

These findings direct attention to the preservation of correctness. An earlier defect can become part of the environment from which agents infer how the system ought to work. With each new feature, preserving the behavior of the preceding versions becomes an increasingly important part of the assignment.

## 10. From writing code to shipping software

An NBER working paper, [Writing Code vs. Shipping Code](https://doi.org/10.3386/w35275), published in May and revised in September, examined data from more than 500,000 GitHub developers. The estimated cumulative gains across generations of coding tools, through autonomous agents, were quite different at each stage.

| Activity | Estimated cumulative increase |
|---|---:|
| Commits | 240% |
| Projects | 80% |
| Releases | 30% |

Each row estimates the increase in a separate activity. The study is observational, remains a working paper, and its authors disclosed relevant commercial relationships. In four software marketplaces, more new applications appeared without a corresponding increase in total usage.

A separate [enterprise study](https://arxiv.org/abs/2607.01904), covering 802 developers and 196,212 pull requests, found that a company eventually doubled accepted changes per engineer. The gains emerged over months of adoption. Review load per reviewer also doubled, and automated review expanded substantially.

The company achieved its objective. Some costs shifted to other stages of the process. If one developer saves five hours implementing a change while another spends three additional hours reviewing and correcting it, the organization has saved two hours of labor rather than five, assuming the remaining work is unchanged.

Measuring productivity is itself difficult. In a [February update](https://metr.org/blog/2026-02-24-uplift-update/), METR explained that increasing reluctance to work without AI and concurrent agent use undermined a follow-up experiment's ability to estimate contemporary speedups. Its earlier slowdown result describes work performed with tools available in 2025.

As implementation becomes cheaper, requirements, integration, review, deployment, and actual usefulness account for a greater share of what it takes to deliver an acceptable result, to the extent that their costs remain unchanged.

## 11. Why the world's best programmers can praise AI and still struggle with it

Five overlapping factors help explain the apparent contradiction:

| Factor | Question |
|---|---|
| Capability and baseline | What can the AI do, and how much does that improve the user's previous capability? |
| Task selection | What was delegated, with which model and environment? |
| Human contribution | Who supplied the design decisions, constraints, and verification methods? |
| Acceptance criteria | What quality is required, and which known trade-offs are acceptable? |
| Detection | What defects can the user or verification system discover? |

A beginner can experience a dramatic improvement and obtain a genuinely useful result. An expert can constrain an agent to a verifiable problem and achieve extraordinary performance, yet struggle to trust its architectural decisions in another project. Another user may miss defects in a superficially successful application. Each of these experiences has a place in the same explanation.

Reliable reference implementations, clear requirements, reproducible defects, objective performance criteria, and preserved existing behavior are recurring conditions favorable to delegation. Interacting or unstated requirements, new architectural decisions, incomplete verification, and inherited errors expose other demands on agents. The relative difficulty of particular tasks depends on the model and its working environment.

The boundary is moving. **Chris Wellons**, developer of w64devkit, described in [an October article](https://nullprogram.com/blog/2026/10/04/) how a newer Claude model helped replace the static website generator he had used for 15 years. The replacement followed his preferred coding style, required no external dependencies, and generated his site extremely quickly. His earlier experiences with AI had fallen short of the same standards.

Like Hotz's recent experience, this is evidence of a moving frontier. A well-defined tool with an established output to compare against also illustrates the conditions under which the frontier can be extended. Engineering assignments with substantially different requirements deserve their own evaluation.

## Conclusion

AI can outperform exceptional developers on particular assignments, make previously uneconomical projects feasible, and substantially increase the output of engineering teams. A person can recognize all these achievements while reporting serious and recurring limitations.

A specific technical criticism requires a specific technical answer, not a success story from a different task. Questions about architecture, correctness, and maintainability have to be answered against the requirements of the software itself. Continuous development adds a further obligation: preserving everything that previously worked as the system changes.

Consider the evidence required for three separate propositions:

**AI can help people produce software.**

**AI can produce high-quality software.**

**AI can independently perform software engineering at a reliably high level.**

The first is well established. The second has been demonstrated under various conditions. The third requires broader evidence: making and preserving engineering decisions, satisfying constraints, identifying failures, and reliably establishing quality.

Better prompts and more powerful models can improve outcomes. The question is whether they eliminate the need for particular engineering responsibilities or help knowledgeable people perform those responsibilities more efficiently.

The developers discussed here have no shortage of AI success stories. Precisely because they understand and benefit from these tools, their accounts of the remaining problems deserve attention. Those accounts reveal where improved models, better verification, and more effective development methods could have the greatest impact.

**The question is how much of the engineering intelligence behind the software came from the AI, how much was supplied by its users and existing systems, and how much of the apparent quality has actually been established.**

---

*Scope and limitations: All cited publications appeared in 2026; some use earlier observations. The accounts and studies are selected cases rather than a representative sample. Benchmark findings apply to particular models and environments; observational comparisons remain subject to confounding. Several papers are preprints, and vendor reports involve commercial interests. The five-factor framework is an interpretive synthesis whose causal relationships and predictive value remain to be tested. Judging an individual user's competence requires evidence beyond that user's reported AI experience. Original sources are linked throughout.*
