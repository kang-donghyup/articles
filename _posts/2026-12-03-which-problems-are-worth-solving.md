---
title: "If AI Can Solve Problems, Who Decides Which Problems Are Worth Solving?"
date: 2026-12-03 00:00:00 +0900
description: "What research and firsthand accounts from 2026 reveal about discovering problems, choosing research directions, and establishing the value of increasingly abundant solutions."
---

*How the falling cost of solving problems changes the value of discovering them, challenging assumptions, and connecting knowledge.*

In August 2026, a group of mathematicians published [an account of an investigation spanning more than five weeks conducted with AI](https://arxiv.org/abs/2608.11195). They were trying to improve known bounds on the Grothendieck constant, a quantity important in mathematics and optimization.

Their AI system was capable of substantial mathematical work. Yet several attempts to improve an upper bound kept encountering a similar obstruction. Trying another approach to the same objective was becoming less promising.

The researchers proposed a different question. Could the obstruction itself be turned into a mathematical result? Instead of trying to overcome it, could they establish that it applied more generally and use it to improve a lower bound?

The AI contributed to the resulting mathematical progress. The researchers used information the system had already accumulated to change what the investigation was trying to establish.

That same month, a different group published [The Problem Is the Problem: Towards Scalable Mathematical Discovery](https://arxiv.org/abs/2608.16977). Their system was designed to find mathematical problems in the literature, attempt solutions, and recommend promising results. Rather than supplying an individual problem, the researchers could specify an area of mathematics and let the system discover problems within it.

One study illustrates the value of human direction in research that AI is capable of performing. The other demonstrates that some of the work of finding and choosing problems can itself be automated. Both report genuine mathematical progress in preprints describing particular research settings. The reproducibility of those results across other domains remains an open question.

**If producing solutions becomes substantially easier, what determines whether those solutions are worth producing in the first place?**

*Disclosure: AI was used extensively in researching, synthesizing, drafting, and revising this article. This is a critical synthesis of selected firsthand accounts and research published in 2026, rather than an original experiment or systematic literature review.*

## 1. The work that goes into discovering something

Most evaluations of AI begin with a question or assignment. Someone has already decided what the system should investigate, often with a way of checking whether its answer is correct.

These evaluations can demonstrate extraordinary capabilities. They leave another question unanswered: could the system have identified the assignment itself, recognized its importance, or discovered a more important question in the course of solving it?

Consider a company that is losing customers. It might ask an AI to develop a more effective recommendation system, reduce loading times, analyze complaints, or investigate why customers leave. The first three assignments already contain assumptions about where useful work might be done. The fourth leaves considerably more open.

A technically excellent recommendation system would be of little help if customers were leaving because they could not complete payments. Improving recommendations would be the successful implementation of the wrong intervention.

Several different activities can be distinguished:

| Activity | Question being answered |
|---|---|
| Choosing an objective | What are we trying to improve or understand? |
| Finding a problem | What is unknown, inadequate, or unexpectedly happening? |
| Formulating the problem | How can we investigate it in a useful way? |
| Choosing a direction | Which question or approach deserves the available resources? |
| Solving the problem | Can we obtain a correct answer or effective intervention? |
| Revising the direction | What does the investigation tell us to do next? |
| Establishing the contribution | What have we actually learned or made possible? |

These activities overlap. New findings can change the original question. A good solution can expose a previously unnoticed problem, and a failed experiment can be more informative than a successful one.

Scientists are already delegating some of these activities. OpenAI's [November 2026 report on how scientists use ChatGPT](https://openai.com/index/science-at-the-frontier/) analyzed more than 580,000 scientific messages from 1,819 academic scientists. The roles users requested varied considerably across activities.

In the report's subset of 28,319 messages concerning five ideation activities, the average proportion requesting AI to formulate a target was 85.1% for literature-gap identification and 69.3% for brainstorming research directions. For hypothesis generation, 72.6% instead contained a target supplied by the scientist.

The provider used automated classification to estimate these task-specific averages across participating scientists. The figures describe requests for assistance; independent origination, adoption, and usefulness of discoveries would require separate measurements.

Scientists are using AI to help determine what to investigate. How well the resulting proposals serve their research is a further question.

## 2. Sometimes the important discovery changes the original question

The Grothendieck constant investigation is worth examining more closely.

The team led the system through different mathematical approaches. When attempts at improving an upper bound encountered a recurring obstacle, that obstacle became the subject of a new investigation. The researchers also describe intervening when progress on a restricted case was being confused with progress on the more general problem.

The decisive intervention concerned what the accumulated results meant. Recognizing their implications changed the work the system needed to perform.

The research history documents a productive change of direction and the subsequent technical work performed with AI. Establishing whether the system would have reached the same direction independently would require a matched autonomous run.

A different kind of intervention appears in [Slava Krushkal's September paper on four-dimensional topology](https://arxiv.org/abs/2609.25198). Krushkal, a mathematician at the University of Virginia, introduced a concept called collision rank. It allowed questions arising in the study of four-dimensional spaces to be investigated through properties of mathematical groups.

In a [November interview](https://as.virginia.edu/news/ai-transforms-mathematics-uva-researcher-sees-collaboration-key), he described supplying the mathematical reformulation and using AI to explore the resulting problem space. The work produced new examples relevant to the original topology question. The attribution of the division of labor is his account, and the mathematical paper is a preprint.

The human contributions differed: one involved interpreting failed attempts and changing direction; the other involved connecting mathematical fields to make a different kind of investigation possible. In either case, counting the final text or calculations would reveal little about those decisions.

The value of these contributions depends on the validity of the connection, the evidence for changing direction, and the progress made possible by pursuing the new question.

## 3. What happens to interesting ideas when researchers try them?

In November, Xuemei Gu and Mario Krenn published [a study of AI-generated scientific ideas in PNAS](https://doi.org/10.1073/pnas.2611349123). More than 100 research group leaders evaluated over 4,400 ideas personalized to their research interests.

The mean interest rating was 2.40 out of 5. About 24.9% received ratings of four or five. Providing the model with concept combinations extracted from a large scientific knowledge graph yielded similar average interest to the simpler GPT baseline using publication titles.

A substantial number of the ideas interested actual scientists. More elaborate combinations offered little advantage on that measure. Whether an interesting proposal leads to a useful result takes a different kind of investigation.

A particularly informative experiment was published at ICLR 2026. In [The Ideation–Execution Gap](https://openreview.net/forum?id=Fllp8l6Puy), Chenglei Si and colleagues moved beyond evaluating research proposals and asked researchers to carry them out. Forty-three completed the assigned projects, spending an average of 103 hours each. Nineteen projects originated from human proposals and 24 from AI proposals.

The mean ratings changed as follows:

| Evaluation criterion | Human idea: before | Human idea: after | AI idea: before | AI idea: after |
|---|---:|---:|---:|---:|
| Novelty | 4.91 | 4.90 | 5.78 | 4.73 |
| Excitement | 4.40 | 4.48 | 5.65 | 3.90 |
| Effectiveness | 4.83 | 4.78 | 6.00 | 4.13 |
| Overall | 4.60 | 3.97 | 5.38 | 3.41 |

These are mean ratings on ten-point scales. The declines for AI-origin ideas relative to human-origin ideas were statistically significant on all four criteria after the study's adjustment for multiple comparisons. At the project level, the final between-group differences remained statistically inconclusive: the study could establish neither a difference in final quality nor equivalence.

The experiment used Claude 3.5 Sonnet and concerned a particular area of language-model research, with a limited sample and different reviewers at the proposal and completion stages. Its findings describe that earlier generation of AI.

Its value lies in measuring how the apparent quality of an idea changes when someone actually tries it. The contemporary comparison remains open.

Imagine a research proposal that connects two fields in a way nobody has attempted. The connection sounds remarkable. After six months of work, the researcher discovers that a condition necessary for the connection to hold is almost never satisfied. The project has revealed a limitation of a seemingly novel idea.

That can happen to anyone. A convincing proposal is an invitation to investigate; execution may change the evaluation considerably.

## 4. A system can recognize a good question without being able to come up with it

Another November preprint, [IdeaTaste](https://arxiv.org/abs/2611.03424), compared AI research proposals with work that researchers actually published in 2026. The systems had access to a literature corpus restricted to material available before that year. The evaluation covered six models, four research areas, and more than 90,000 proposals.

Relative to the study's human reference levels, the models achieved approximately 26% of the citation matching and 18% of the idea matching. Both are normalized similarity measures. Experts evaluating a subset of the proposals also identified a greater deficit in anticipated success than in presentation quality.

A valuable question could be one that researchers have neglected, while a widely pursued question could turn out to be unproductive. Matching later publications measures similarity to observed research choices under particular conditions. Establishing the value of those choices requires further evidence.

A more specific distinction emerges in [Re-Search](https://arxiv.org/abs/2611.14487), published later that month. The authors constructed a questioning game from 200 ICML papers. Given a problem, models could ask questions and receive binary feedback to help reconstruct a known research solution.

Some of the models performed much better when supplied with additional candidate questions and hypotheses. They could select useful questions that they had difficulty generating themselves.

The game used an answer already known to the evaluators and artificial feedback. Within that controlled setting, the intervention isolates a capability an end-to-end score would conceal. Discovering important new scientific problems presents a broader challenge.

Consider two systems investigating a problem:

| | System A | System B |
|---|---|---|
| Directions considered | Three unpromising approaches | The same three, plus a promising fourth |
| Ability to select the best available direction | Excellent | Excellent |
| Result | A poor research direction | A promising research direction |

Both systems judge the available options equally well. System A simply never considers the useful one.

Now imagine that both systems consider all four directions, but only one chooses the fourth. That is a different problem requiring a different improvement.

Better generation, better selection, and better recognition of when the available options are inadequate are distinct capabilities. A person can make a valuable contribution by identifying an alternative an AI did not consider, even when the AI would have recognized its value if it had been presented with it. The opposite division of labor is possible as well.

## 5. AI is already making research decisions, sometimes more efficiently than experts

Research systems are beginning to perform several of these activities together.

The mathematical discovery system introduced in August is a direct counterexample. Zheng and colleagues' [Find, Attempt, and Recommend pipeline](https://arxiv.org/abs/2608.16977) searched a corpus of mathematical papers for unresolved questions, attempted their solutions, and screened the resulting work.

In its combinatorics pilot, the authors reported:

| Stage | Count |
|---|---:|
| Relevant papers identified | 5,245 |
| Candidate problems extracted | 6,453 |
| Candidates retained as apparently open and well-posed | 4,717 |
| Claimed resolutions | 1,050 |
| Results retained after automated judging | 598 |
| Results retained after further grading | 77 |
| Selected results manually checked by the authors | 15 |

All 15 checked results were judged mathematically correct by the authors, although one had already been established elsewhere. The authors selected that subset for interest. Estimating the correctness and novelty of all 77 recommended results or all 598 candidates would require broader verification.

The system performed real work in identifying which questions to attempt and which outcomes deserved attention. The choice of combinatorics as the field of inquiry remained an upstream decision.

Experimental judgment can also be evaluated separately from implementation. In October, [TasteVal](https://arxiv.org/abs/2610.06824v2) compared AI systems with 24 human experts across eight machine-learning research problems. A fixed coding agent implemented the experiments; the participants decided what to try and how to interpret the results.

Claude Opus 5.5 achieved an estimated experimental-compute efficiency multiplier of 2.30 relative to the study's expert baseline (95% confidence interval: 1.15–4.37). The comparison uses the best human attempt from at least two experts per task. Two models refused one task; the advantage for Opus 5.5 remained in a seven-task sensitivity analysis.

The 2.30 multiplier concerns experimental compute efficiency on supplied problems with measurable feedback. The broader tasks of identifying a research field and establishing its scientific importance remain outside that evaluation. The preprint relies on problems that remain private.

There is also evidence from outside machine learning. In 2026, Nature published [Co-Scientist](https://doi.org/10.1038/s41586-026-10644-y) and [Robin](https://doi.org/10.1038/s41586-026-10652-y), systems that generate and prioritize scientific hypotheses. Robin used laboratory feedback to guide subsequent experiments, identifying candidates with evidence of biological activity in vitro. Humans supplied the disease area, conducted laboratory experiments, and returned the results. Robin used models available in early 2025; clinical efficacy remains to be established.

These achievements extend AI’s demonstrated capabilities from implementation and calculation into research judgment and discovery.

## 6. Why can the same technology still struggle to conduct valuable research?

On October 20, researchers associated with CRUX published [follow-up experiments on open-ended AI research](https://cruxevals.com/research-notes/crux-2-follow-up/). They gave newer frontier models research questions from unpublished machine-learning work and allowed them substantial resources for independent investigation. The original researchers assessed the resulting manuscripts.

Both papers assessed in the follow-up received reject judgments. There had been improvements in the ability to perform experiments, but the resulting scientific contributions were still insufficient in the evaluators' assessments. The judgments came from the original researchers examining deliberately selected cases, outside formal journal review. The prevalence of such failures across research remains unknown.

In contrast, [Station](https://arxiv.org/abs/2610.08927), an October preprint, reported recovering 62.7% of reference-paper findings using an environment that encourages exploration and reflection, compared with substantially lower recovery under several other agent configurations. The questions were supplied, and the evaluation used findings already established in the reference papers.

The two studies examine different kinds of research progress. Station shows how informative feedback and an exploratory environment can improve research execution. CRUX asks whether the resulting work makes a sufficiently valuable new contribution to an unfamiliar problem.

The relevant conditions include the specificity of the objective, the availability of useful alternatives, the speed and informativeness of feedback, and the system’s ability to recognize when its current strategy has ceased to be productive.

In a well-defined experiment, a metric can sometimes establish the significance of an improvement. An open scientific problem may require a further investigation simply to decide whether an improvement matters.

## 7. Discovering useful questions outside academic research

On November 3, **Simon Willison**, an independent developer and co-creator of Django, published [a small experiment on his own website](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/).

A research announcement had reported that advanced AI models could interpret neural-network weights. Willison separated two questions: understanding the numbers representing a network's weights, and using computational tools to analyze or manipulate the network. He then investigated whether the first capability was available in a smaller model he could run on his laptop.

His experiment involved neural networks associated with four games. Qwen 3.8 27B identified Pac-Man, Pong, and Breakout, but not Freeway. He published the commands and outputs rather than reporting only a successful example.

The small, four-example investigation added evidence about a specific question left open by the original announcement, at a different scale and under different conditions. A broader sample would be necessary to establish how generally the capability holds.

In another field, **Ahmer Khan and Tom Vaillant** published [an investigation into forced displacement in Assam](https://interactive.thenewhumanitarian.org/stories/2026/03/24/india-assam-evictions-forced-displacement) in March. They brought together official records, legal documents, satellite imagery, and field reporting to establish a picture of demolitions that was unavailable from any one source. Vaillant had [described the AI-assisted investigative tools](https://buriedsignals.com/articles/maz-cli-workshop) used in this work. Independent corroboration and interviews formed part of the reporting, making the separate contribution of AI difficult to quantify.

These are very different activities, with different standards of evidence. Both illustrate the distinction between distributing existing information and investigating what existing information can establish when examined differently or combined with new evidence.

The quality of the question, investigation, and evidence determines the contribution, irrespective of institutional affiliation.

As the cost of acquiring technical capabilities falls, someone with an important observation but limited ability to conduct the necessary analysis may find an investigation newly feasible. Someone with advanced technical capabilities but no useful question may instead produce more technically sophisticated work of little consequence.

Whether this possibility changes the distribution of scientific achievement is an empirical question.

## 8. Does cheaper execution make good judgment more valuable?

It is tempting to conclude that as the cost of solving problems declines, knowing which problems to solve must become more valuable. Under some conditions, that is exactly what happens.

Imagine a research group with a budget of 120 units. Its existing method for choosing projects yields one unit of expected, independently established contribution per completed project. A better method yields 1.5 units per project but costs 20 units to develop and apply across the entire group of projects. Each project costs the same amount to execute and validate, and there are enough distinct worthwhile projects available.

| Cost per project | Existing method | Better method | Additional expected contribution |
|---|---:|---:|---:|
| 10 units | 12 projects × 1 = 12 | 10 projects × 1.5 = 15 | 3 |
| 2 units | 60 projects × 1 = 60 | 50 projects × 1.5 = 75 | 15 |

The same improvement in selection becomes much more valuable because it applies to more projects. The cost of developing the better method is incurred only once in this example.

Now suppose the better method instead requires two additional units of effort to assess and select each project, with no initial cost. It still raises the average contribution from one unit to 1.5 units.

| Cost per project before additional selection | Existing method | Better method | Additional expected contribution |
|---|---:|---:|---:|
| 10 units | 12 projects × 1 = 12 | 10 projects × 1.5 = 15 | 3 |
| 2 units | 60 projects × 1 = 60 | 30 projects × 1.5 = 45 | −15 |

The method that was worth using when projects were expensive is no longer worth using when they are cheap. It still selects better projects. The problem is that the effort involved in selecting each one has become expensive relative to the effort involved in carrying it out.

These hypothetical calculations assume stable expected contributions, distinct projects, a common resource budget, and no separate validation limit. In practice, validation may remain expensive even as execution becomes cheap, and the supply of worthwhile projects is finite.

The economic value of an improvement in judgment depends on what it costs to obtain and how widely it can be applied.

A useful insight, a new method of framing a recurring problem, or a better automated selection process can have extraordinary leverage when it improves many subsequent decisions. Lengthy deliberation about every cheap and reversible investigation may have the opposite effect.

## 9. It may become less important to choose the right problem before beginning

Cheaper execution can also change the point at which a decision is worth making.

Suppose a person has three plausible explanations for an unexpected result. Previously, investigating each would have required several months. Choosing carefully before committing the available resources was essential.

If an AI system can now conduct a useful preliminary investigation of each explanation in an afternoon, the person can postpone the initial choice. The investigations themselves can supply information about which explanation deserves further attention.

The decision can now be made later, with evidence that would previously have been too expensive to obtain.

The mathematical discovery pipeline discussed earlier is one version of this approach. Instead of requiring someone to select every promising problem before work begins, it attempts a larger collection of problems and subsequently evaluates the results. In July, [de Véricourt and colleagues](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7117778) also examined the sequencing of AI-assisted scientific inquiry under uncertainty about the feasibility of hypotheses and the reliability of AI. Their working paper addresses when it is worthwhile to test AI-generated hypotheses rather than treating the value of assistance as constant throughout a project.

Cheap exploration is especially useful when candidates are genuinely different and preliminary results provide reliable information about their merits. If a hundred investigations are minor variations of the same mistaken premise, little may be learned. If their results are evaluated by a misleading metric, increasing the number of attempts can make the best-looking result more misleading rather than more convincing.

The ability to conduct many trials may therefore reduce the need to select the best initial direction while increasing the need to interpret what those trials reveal.

Persistence has to be judged against the information accumulated during an investigation. The AI in the Grothendieck constant investigation encountered information that could be used to change the question. A system that treats every failed attempt as a reason to try another implementation can miss what the attempts themselves have established. Conversely, abandoning a difficult direction simply because a few attempts failed can be equally unproductive.

What matters is how new evidence changes the value of continuing, revising, or abandoning an investigation.

## 10. Individual productivity and the breadth of collective inquiry

In January, Nature published [Artificial intelligence tools expand scientists' impact but contract science's focus](https://doi.org/10.1038/s41586-025-09922-y), a study of approximately 41.3 million natural-science papers. The authors found substantially higher publication and citation outcomes among scientists associated with AI use, alongside a contraction in collective research breadth.

The reported reduction in the breadth of research topics was 4.63%; the reduction in their measure of researcher engagement was 22%. The study uses historical observational data encompassing AI methods beyond large language models. The causal effects of contemporary agents remain to be established.

A separate [2026 study by Bianchini and colleagues](https://doi.org/10.1016/j.respol.2026.105478), based on more than 80 million publications across over 170 research fields from 2005 to 2023, associated AI-related research with higher measures of article-level novelty and citation impact, with differences across fields.

How could research become more novel while the breadth of inquiry decreases?

Imagine that ten laboratories previously investigated ten different subjects. Now eight discover an effective way to use AI in the same particularly promising area. Each may produce original, useful research within it. The resulting body of work may contain more discoveries and yet devote less attention to other areas.

A field can produce more original articles while concentrating its efforts on fewer subjects. The two studies measure different populations and constructs; testing the specific mechanism illustrated here would require further evidence.

A related pattern appears in product innovation. [Terwiesch and colleagues](https://doi.org/10.1177/10591478261474243) studied AI-generated product ideas for college students in 2026. The ideas performed well on measures of stated purchase intent, but showed limitations in novelty and diversity across the set. The authors also found that varying generation methods and enlarging the pool could mitigate some of the coverage limitations. Actual market demand remains a separate empirical question.

The quality of individual options and the coverage of the space of possible options both matter. This applies at the level of entire research communities as well as individual AI systems.

## 11. Who will evaluate the growing supply of worthwhile results?

A result can be correct but already known. A result can be novel but unimportant. A promising claim can be contradicted by evidence that its author has not examined.

Each requires a different kind of evaluation. And evaluation itself consumes resources.

Imagine a research community that receives 100 candidate results and can properly investigate ten of them. Now AI enables it to receive 1,000. Suppose the proportion of genuinely useful results actually improves, from 5% to 10%.

| Hypothetical condition | Before | After |
|---|---:|---:|
| Candidate results | 100 | 1,000 |
| Genuinely useful results | 5 | 100 |
| Results the community can fully evaluate | 10 | 10 |
| Useful results found on average if evaluation is randomly allocated | 0.5 | 1 |

The supply of useful results has increased twentyfold. The expected number found by that limited, deliberately simple evaluation process has doubled. An effective screening system could do much better. Improving evaluation capacity or the quality of screening changes the outcome.

In this simplified model, evaluation determines how much of the larger supply becomes available as established knowledge. Real peer review uses more selective processes, with their own difficulties. A filter that eliminates too many unfamiliar ideas can prevent potentially important results from receiving the attention needed to establish their significance.

In 2026, the editors of Organization Science published [More Versus Better](https://doi.org/10.1287/orsc.2026.ed.v37.n3), analyzing 6,957 initial submissions and 10,389 reviews entered as text. They documented a 42% increase in submissions in the studied comparison, alongside changes in detected AI writing and review measures. The analysis uses imperfect text classifiers and indicators such as readability; causal effects on originality and research quality remain undetermined. The additional submissions themselves create an editorial burden.

The same distinction matters when a person publishes a technical analysis, a product report, or an explanation of a scientific discovery. The cost of producing another document may be negligible to the author while the cost of determining whether it contains anything worth knowing remains substantial for the reader.

Whether online information has become less valuable requires separate evidence. The underlying concern is the widening gap that can develop between the cost of producing information and the cost of finding what is worth knowing.

## 12. What actually constitutes an intellectual contribution?

In [Mathematics in the Age of AI](https://arxiv.org/abs/2608.16753), published in August, Terence Tao examined the implications of AI for mathematics under the assumption that it can perform substantial research-level work. One of the questions this raises concerns the aims of mathematical research itself: the significance of results, their relationship to other ideas, and the understanding they make possible.

A correct proof is a genuine achievement. But a field in which thousands of correct proofs can be produced cheaply still needs to establish which results illuminate something important and which are useful for further inquiry. In some circumstances the best way to do that may itself involve AI.

There is a parallel problem for people using these systems. Someone who writes none of a research report may have supplied its central question, recognized an inconsistency in the evidence, designed the investigation, or identified the explanation that made the findings intelligible. Someone who writes every sentence may have done little more than reproduce familiar information. The reverse is also possible.

Counting who wrote the sentences reveals little about the intellectual contribution. A better starting point is what changed as a consequence of the work.

| Claim about the work | What would support it? |
|---|---|
| It identifies an overlooked problem | Evidence that the gap actually exists and is consequential |
| It connects previously separate ideas | A connection that is valid and has explanatory or practical consequences |
| It produces new knowledge | A result or justified conclusion not established by the prior evidence alone |
| It resolves an apparent contradiction | An explanation accounting for the conflicting observations and surviving plausible alternatives |
| It selects a better research direction | Evidence that the decision improves the use of resources or leads to a more informative outcome |

A synthesis can make a substantive contribution by showing why apparently conflicting studies are compatible. Its explanation must account for what those studies actually measured, withstand plausible alternatives, and add something to the existing understanding.

An important unresolved question may deserve more attention than a novel but inconsequential one. A well-grounded negative finding may prevent years of unproductive research, even when the original objective remains unattained.

Finally, choosing a scientific question within a disease area, choosing which disease to study, and choosing how society should allocate resources among competing needs are different decisions. Correct technical predictions can inform all of them. The last two also require judgments about whose needs matter and how to weigh competing priorities.

The intellectual contribution lies in the objectives pursued, the consequential decisions made along the way, the evidence supporting those decisions, and the resulting improvement in what we know or can do.

## Conclusion

AI can already help find research questions, formulate hypotheses, select experiments, and discover results. Some of these activities can be performed remarkably well. In other settings, systems conduct extensive technically competent work without recognizing a more promising direction or establishing a contribution worth the effort.

Problem discovery, evaluation, execution, and validation can advance at different rates. The evidence reviewed here shows how progress in one can expose limitations in another.

Cheaper execution can make a useful insight applicable to far more work. It can also make painstaking advance selection unnecessary, allowing a question to be investigated before deciding whether to commit to it. And when the supply of results outgrows the capacity to evaluate them, progress can depend on an activity that has little to do with generating another solution.

Advances in AI’s own problem discovery and judgment could change this allocation of work again. The appropriate measure of that progress is the quality and consequences of the problems it chooses.

**As our ability to solve problems expands, how well are we discovering the problems whose solutions would change something that matters — and establishing that they have?**

---

*Scope and limitations: All cited publications or publication versions appeared in 2026. Some describe earlier experiments or analyze historical observations; the article distinguishes these from evidence about contemporary AI systems. Mathematical and benchmark studies include preprints, provider reports and selected cases. Their findings apply to particular settings; representative success rates, long-term comparative advantages, and causal effects across research fields require further investigation. Resource calculations and examples are hypothetical. The proposed distinctions are an interpretive synthesis whose general validity and historical priority remain open to examination. Original sources are linked throughout.*
