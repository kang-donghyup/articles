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

These preprints describe mathematical progress through different divisions of work. In one, humans changed the question; in the other, a system searched for questions to pursue. As AI takes on more of the investigation, the significance of its work depends increasingly on which problems it attempts and what their solutions establish.

*AI was used extensively in researching, synthesizing, drafting, and revising this article. The analysis draws on selected firsthand accounts and research published in 2026, including studies of earlier tools and historical observations.*

## Discovery involves decisions about what to investigate

Most evaluations of AI begin with a question or assignment. Someone has already decided what the system should investigate, often with a way of checking whether its answer is correct.

Success demonstrates the ability to carry out that assignment. Identifying it, recognizing its importance, and discovering a better question during the investigation require further decisions.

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

The provider estimated these task-specific averages through automated classification across participating scientists. They document requests for help in determining what to investigate, without following the proposals through adoption or evaluating the resulting discoveries.

## An investigation can reveal a better question

The Grothendieck constant investigation is worth examining more closely.

The team led the system through different mathematical approaches. When attempts at improving an upper bound encountered a recurring obstacle, that obstacle became the subject of a new investigation. The researchers also describe intervening when progress on a restricted case was being confused with progress on the more general problem.

Interpreting the accumulated results changed the work the system needed to perform. The recorded sequence establishes the researchers' intervention and the subsequent AI-assisted progress. It leaves the counterfactual outcome of a fully autonomous investigation undetermined.

A different kind of intervention appears in [Slava Krushkal's September paper on four-dimensional topology](https://arxiv.org/abs/2609.25198). Krushkal, a mathematician at the University of Virginia, introduced a concept called collision rank. It allowed questions arising in the study of four-dimensional spaces to be investigated through properties of mathematical groups.

In a [November interview](https://as.virginia.edu/news/ai-transforms-mathematics-uva-researcher-sees-collaboration-key), Krushkal described supplying the mathematical reformulation and using AI to explore the resulting problem space. His preprint presents new examples relevant to the original topology question; the interview supplies his account of the division of labor.

The human contributions differed: one involved interpreting failed attempts and changing direction; the other involved connecting mathematical fields to make a different kind of investigation possible. In either case, counting the final text or calculations would reveal little about those decisions.

Their contributions made different investigations possible. The mathematical connection and the interpretation of the failed attempts mattered through the progress they enabled.

## Attractive ideas face a further test in execution

In November, Xuemei Gu and Mario Krenn published [a study of AI-generated scientific ideas in PNAS](https://doi.org/10.1073/pnas.2611349123). More than 100 research group leaders evaluated over 4,400 ideas personalized to their research interests.

The mean interest rating was 2.40 out of 5. About 24.9% received ratings of four or five. Providing the model with concept combinations extracted from a large scientific knowledge graph yielded similar average interest to the simpler GPT baseline using publication titles.

Interest from scientists gives a proposal a reason to be investigated. Carrying it out tests whether that initial promise survives contact with the problem.

A particularly informative experiment was published at ICLR 2026. In [The Ideation–Execution Gap](https://openreview.net/forum?id=Fllp8l6Puy), Chenglei Si and colleagues moved beyond evaluating research proposals and asked researchers to carry them out. Forty-three completed the assigned projects, spending an average of 103 hours each. Nineteen projects originated from human proposals and 24 from AI proposals.

The mean ratings changed as follows:

| Evaluation criterion | Human idea: before | Human idea: after | AI idea: before | AI idea: after |
|---|---:|---:|---:|---:|
| Novelty | 4.91 | 4.90 | 5.78 | 4.73 |
| Excitement | 4.40 | 4.48 | 5.65 | 3.90 |
| Effectiveness | 4.83 | 4.78 | 6.00 | 4.13 |
| Overall | 4.60 | 3.97 | 5.38 | 3.41 |

These are mean ratings on ten-point scales. The declines for AI-origin ideas relative to human-origin ideas were statistically significant on all four criteria after the study's adjustment for multiple comparisons. At the project level, the final between-group differences remained statistically inconclusive: the study could establish neither a difference in final quality nor equivalence.

The experiment followed proposals through execution in a particular area of language-model research, using Claude 3.5 Sonnet. Its limited sample and different reviewers at the two stages affect interpretation of the ratings. The results concern that earlier model generation.

Imagine a research proposal that connects two fields in a way nobody has attempted. The connection sounds remarkable. After six months of work, the researcher discovers that a condition necessary for the connection to hold is almost never satisfied. The project has revealed a limitation of a seemingly novel idea.

The proposal's apparent originality would have concealed a condition essential to its success. Execution exposed what the initial evaluation missed.

## Generating a direction and recognizing its value

Another November preprint, [IdeaTaste](https://arxiv.org/abs/2611.03424), compared AI research proposals with work that researchers actually published in 2026. The systems had access to a literature corpus restricted to material available before that year. The evaluation covered six models, four research areas, and more than 90,000 proposals.

Relative to the study's human reference levels, the models achieved approximately 26% of the citation matching and 18% of the idea matching. Both are normalized similarity measures. Experts evaluating a subset of the proposals also identified a greater deficit in anticipated success than in presentation quality.

Those measures assess resemblance to observed research choices. A neglected question could be valuable, and a widely pursued question could prove unproductive. Similarity to published work and scientific importance are separate properties.

A more specific distinction emerges in [Re-Search](https://arxiv.org/abs/2611.14487), published later that month. The authors constructed a questioning game from 200 ICML papers. Given a problem, models could ask questions and receive binary feedback to help reconstruct a known research solution.

Some of the models performed much better when supplied with additional candidate questions and hypotheses. They could select useful questions that they had difficulty generating themselves.

Because the game used known answers and artificial feedback, supplying candidates isolated the ability to select among questions from the ability to generate them. An overall success score would conceal that difference.

Consider two systems investigating a problem:

| | System A | System B |
|---|---|---|
| Directions considered | Three unpromising approaches | The same three, plus a promising fourth |
| Ability to select the best available direction | Excellent | Excellent |
| Result | A poor research direction | A promising research direction |

Both systems judge the available options equally well. System A simply never considers the useful one.

Now imagine that both systems consider all four directions, but only one chooses the fourth. That is a different problem requiring a different improvement.

Generating useful directions, selecting among them, and recognizing an inadequate set of options are distinct capabilities. Introducing an overlooked alternative can make a substantive contribution even when a collaborator would have recognized its value immediately.

## AI can search for questions and choose experiments

The work of generating and selecting research directions can itself be automated. Zheng and colleagues' [Find, Attempt, and Recommend pipeline](https://arxiv.org/abs/2608.16977), introduced in August, searched mathematical papers for unresolved questions, attempted solutions, and screened the resulting work.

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

The authors selected those 15 results for interest and judged all mathematically correct, although one was already known. That correctness judgment applies to the selected subset; it supplies no overall correctness or novelty rate for the 77 recommendations or 598 candidates.

The system performed real work in identifying which questions to attempt and which outcomes deserved attention. The choice of combinatorics as the field of inquiry remained an upstream decision.

In October, [TasteVal](https://arxiv.org/abs/2610.06824v2) separated experimental judgment from implementation. It compared AI systems with 24 human experts on eight supplied machine-learning research problems with measurable feedback. A fixed coding agent implemented the experiments; participants decided what to try and how to interpret the results.

Claude Opus 5.5 achieved an estimated experimental-compute efficiency multiplier of 2.30 relative to the study's expert baseline (95% confidence interval: 1.15–4.37). The comparison uses the best human attempt from at least two experts per task. Two models refused one task; the advantage for Opus 5.5 remained in a seven-task sensitivity analysis.

The preprint's 2.30 multiplier measures experimental compute efficiency within those supplied problems, which remain private. Choosing a research field and establishing its scientific importance were outside the evaluation.

Nature's 2026 publications on [Co-Scientist](https://doi.org/10.1038/s41586-026-10644-y) and [Robin](https://doi.org/10.1038/s41586-026-10652-y) describe systems that generate and prioritize scientific hypotheses. Using models available in early 2025, Robin incorporated laboratory feedback into subsequent experiments and identified candidates with evidence of biological activity in vitro. Humans supplied the disease area, conducted laboratory experiments, and returned the results. The reported biological activity does not establish clinical efficacy.

Across these settings, AI performed parts of research judgment and discovery as well as implementation and calculation.

## Research execution and scientific contribution

On October 20, researchers associated with CRUX published [follow-up experiments on open-ended AI research](https://cruxevals.com/research-notes/crux-2-follow-up/). Newer frontier models received questions from unpublished machine-learning work and substantial resources for independent investigation. The original researchers assessed the manuscripts from these selected cases outside formal journal review. Both papers received reject judgments: experimental execution had improved, while the evaluators still found the scientific contributions insufficient.

An October preprint, [Station](https://arxiv.org/abs/2610.08927), reported recovering 62.7% of reference-paper findings using an environment that encourages exploration and reflection, compared with substantially lower recovery under several other agent configurations. Its supplied questions were evaluated against findings already established in reference papers.

The studies address different achievements. Station measures recovery of established findings under different research environments. CRUX evaluates whether an investigation makes a valuable new contribution to an unfamiliar problem. Better execution can help with both, while the second also requires establishing why the result matters.

The relevant conditions include the specificity of the objective, the availability of useful alternatives, the speed and informativeness of feedback, and the system’s ability to recognize when its current strategy has ceased to be productive.

In a well-defined experiment, a metric can sometimes establish the significance of an improvement. An open scientific problem may require a further investigation simply to decide whether an improvement matters.

## Useful questions arise beyond academic research

On November 3, **Simon Willison**, an independent developer and co-creator of Django, published [a small experiment on his own website](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/).

A research announcement had reported that advanced AI models could interpret neural-network weights. Willison separated two questions: understanding the numbers representing a network's weights, and using computational tools to analyze or manipulate the network. He then investigated whether the first capability was available in a smaller model he could run on his laptop.

His experiment involved neural networks associated with four games. Qwen 3.8 27B identified Pac-Man, Pong, and Breakout, but not Freeway. He published the commands and outputs rather than reporting only a successful example.

The four examples added evidence about a specific question left open by the announcement: whether a smaller, locally runnable model could perform the same kind of interpretation. The result was a limited, reproducible investigation at a different scale.

In another field, **Ahmer Khan and Tom Vaillant** published [an investigation into forced displacement in Assam](https://interactive.thenewhumanitarian.org/stories/2026/03/24/india-assam-evictions-forced-displacement) in March. They combined official records, legal documents, satellite imagery, and field reporting to establish a picture of demolitions unavailable from any one source. Vaillant [described the AI-assisted investigative tools](https://buriedsignals.com/articles/maz-cli-workshop) used alongside independent corroboration and interviews. The resulting account reflects that combined reporting process; AI's separate contribution was not quantified.

Both investigations used available information to answer a question that the information had not previously resolved. Their standards of evidence differ, but the contribution in each rests on the quality of the question and investigation, irrespective of institutional affiliation.

As the cost of acquiring technical capabilities falls, someone with an important observation but limited ability to conduct the necessary analysis may find an investigation newly feasible. Someone with advanced technical capabilities but no useful question may instead produce more technically sophisticated work of little consequence.

## The value of judgment depends on its cost structure

Cheaper execution allows a useful improvement in project selection to affect more work. Whether the improvement becomes more valuable depends on the cost of obtaining and applying it.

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

Both hypothetical calculations hold expected contributions stable, assume enough distinct worthwhile projects, and use a common budget without a separate validation limit. If validation remains expensive, cheaper execution alone will permit fewer additional completed projects. A finite supply of worthwhile questions also limits the gains.

The economic value of an improvement in judgment depends on what it costs to obtain and how widely it can be applied.

A useful insight, a new method of framing a recurring problem, or a better automated selection process can have extraordinary leverage when it improves many subsequent decisions. Lengthy deliberation about every cheap and reversible investigation may have the opposite effect.

## Cheap exploration can move selection to a later stage

Cheaper execution can also change the point at which a decision is worth making.

Suppose a person has three plausible explanations for an unexpected result. When investigating each requires several months, choosing carefully before committing resources is essential. If AI can conduct a useful preliminary investigation of each in an afternoon, the person can try all three and choose with evidence that was previously too expensive to obtain.

The mathematical discovery pipeline discussed earlier takes this approach by attempting a larger collection of problems and subsequently evaluating the results. In July, [de Véricourt and colleagues](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7117778) examined when to test AI-generated hypotheses under uncertainty about their feasibility and AI's reliability. Their working paper treats the sequencing of inquiry as a decision that changes during a project.

Cheap exploration is especially useful when candidates are genuinely different and preliminary results provide reliable information about their merits. If a hundred investigations are minor variations of the same mistaken premise, little may be learned. If their results are evaluated by a misleading metric, increasing the number of attempts can make the best-looking result more misleading rather than more convincing.

The ability to conduct many trials may therefore reduce the need to select the best initial direction while increasing the need to interpret what those trials reveal.

The Grothendieck constant investigation shows why interpreting those trials matters. The obstruction encountered during repeated attempts supplied grounds for changing the question. Failure can justify persistence, revision, or abandonment depending on what it reveals about the alternatives. Treating every failed attempt as a call for another implementation discards that information.

## Individual novelty can coexist with narrower collective inquiry

In January, Nature published [Artificial intelligence tools expand scientists' impact but contract science's focus](https://doi.org/10.1038/s41586-025-09922-y), a study of approximately 41.3 million natural-science papers. The authors found substantially higher publication and citation outcomes among scientists associated with AI use, alongside a contraction in collective research breadth.

The reported reduction in the breadth of research topics was 4.63%; the reduction in their measure of researcher engagement was 22%. These associations came from historical observational data encompassing AI methods beyond large language models. They describe that history, without isolating the causal effects of contemporary agents.

A separate [2026 study by Bianchini and colleagues](https://doi.org/10.1016/j.respol.2026.105478), based on more than 80 million publications across over 170 research fields from 2005 to 2023, associated AI-related research with higher measures of article-level novelty and citation impact, with differences across fields.

Novelty within individual articles and breadth across a field can move differently. Imagine ten laboratories that previously investigated ten subjects. Eight then find an effective way to use AI in the same promising area. Each can produce original, useful research while their collective effort covers fewer subjects. This hypothetical example explains the compatibility of the outcomes; the two studies examined different populations and constructs and did not establish this specific mechanism.

A related pattern appears in product innovation. [Terwiesch and colleagues](https://doi.org/10.1177/10591478261474243) studied AI-generated product ideas for college students in 2026, evaluating appeal through stated purchase intent. The ideas performed well on that measure while showing limitations in novelty and diversity across the set. Varying generation methods and enlarging the pool mitigated some coverage limitations. The study measured expressed interest, without establishing actual market demand.

The quality of individual options and the coverage of the space of possible options both matter. This applies at the level of entire research communities as well as individual AI systems.

## Evaluation limits how much useful work becomes established knowledge

Correctness, novelty, and importance require different evaluations. A sound result may already be known; an original one may have little consequence. Assessing those properties consumes resources even when generating another candidate is cheap.

Imagine a research community that receives 100 candidate results and can properly investigate ten of them. Now AI enables it to receive 1,000. Suppose the proportion of genuinely useful results actually improves, from 5% to 10%.

| Hypothetical condition | Before | After |
|---|---:|---:|
| Candidate results | 100 | 1,000 |
| Genuinely useful results | 5 | 100 |
| Results the community can fully evaluate | 10 | 10 |
| Useful results found on average if evaluation is randomly allocated | 0.5 | 1 |

Useful results have increased twentyfold, while the expected number found under random allocation has only doubled. The model isolates the cost of limited evaluation capacity. Effective screening can improve the outcome, and real peer review is selective. Its filters must also give unfamiliar ideas enough attention for their significance to become apparent.

In 2026, the editors of Organization Science published [More Versus Better](https://doi.org/10.1287/orsc.2026.ed.v37.n3), analyzing 6,957 initial submissions and 10,389 reviews entered as text. They documented a 42% increase in submissions in the studied comparison, alongside changes in detected AI writing and review measures. The additional submissions created an editorial burden. The analysis used imperfect text classifiers and indicators such as readability, leaving the causal effects on originality and research quality undetermined.

The same distinction matters when a person publishes a technical analysis, a product report, or an explanation of a scientific discovery. The cost of producing another document may be negligible to the author while the cost of determining whether it contains anything worth knowing remains substantial for the reader.

That gap between production and evaluation can grow even when the proportion of useful results improves, as the hypothetical example demonstrates.

## Intellectual contribution is visible in what the work changes

In [Mathematics in the Age of AI](https://arxiv.org/abs/2608.16753), published in August, Terence Tao examined the implications of AI for mathematics under the assumption that it can perform substantial research-level work. One of the questions this raises concerns the aims of mathematical research itself: the significance of results, their relationship to other ideas, and the understanding they make possible.

A field able to produce thousands of correct proofs cheaply still needs to establish which results illuminate something important or enable further inquiry. AI can also help with that evaluation. The contribution includes the understanding made possible by a result as well as its correctness.

The same distinction applies to people using these systems. A person who writes none of a report may supply its central question, recognize an inconsistency, design the investigation, or explain the findings. Writing every sentence can also amount to reproducing familiar information. Assessing contribution requires identifying the consequential work behind the text:

| Claim about the work | What would support it? |
|---|---|
| It identifies an overlooked problem | Evidence that the gap actually exists and is consequential |
| It connects previously separate ideas | A connection that is valid and has explanatory or practical consequences |
| It produces new knowledge | A result or justified conclusion not established by the prior evidence alone |
| It resolves an apparent contradiction | An explanation accounting for the conflicting observations and surviving plausible alternatives |
| It selects a better research direction | Evidence that the decision improves the use of resources or leads to a more informative outcome |

A synthesis advances understanding when it explains apparently conflicting findings in a way that accounts for what the studies measured and withstands plausible alternatives.

An important unresolved question may deserve more attention than a novel but inconsequential one. A well-grounded negative finding may prevent years of unproductive research, even when the original objective remains unattained.

Finally, choosing a scientific question within a disease area, choosing which disease to study, and choosing how society should allocate resources among competing needs are different decisions. Correct technical predictions can inform all of them. The last two also require judgments about whose needs matter and how to weigh competing priorities.

These choices connect intellectual contribution to the objectives pursued and the evidence supporting consequential decisions along the way.

## Conclusion

AI already participates in discovering questions, selecting experiments, and evaluating results. Its achievements in these activities undermine any fixed division in which humans choose the problems and machines merely solve them. The remaining demands differ across investigations: generating a useful alternative, recognizing its value, interpreting an obstruction, or establishing the importance of a result.

Cheaper execution changes when those decisions are worth making. A reusable improvement in judgment can benefit more projects, while expensive selection repeated for every cheap trial can consume the advantage. Exploration can supply evidence before a commitment is made. When evaluation capacity falls behind the supply of results, finding and validating the useful work becomes a constraint on progress.

People and AI systems can contribute at each stage. Their contribution depends on the questions they introduce, the decisions those questions change, and the knowledge or practical improvements that follow. Choosing which objectives deserve those efforts also involves judgments about whose needs matter. Progress in autonomous discovery should be assessed through the quality and consequences of the problems pursued, including how convincingly their value is established.
