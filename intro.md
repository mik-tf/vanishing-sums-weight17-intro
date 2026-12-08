---
title: 'Can a computer prove that a list is complete? `\\[1.2ex]\large\itshape`{=latex} Introductory text to A machine-checked proof that the 8260 minimal vanishing sums of roots of unity of weight 17 are complete'
description: "An introduction, without needing equations, to what it means for a computer to prove that a list is complete: the reader will understand minimal vanishing sums of weight 17, what a proof assistant checks, and what the Lean proof did and did not cover. Version 1.0.2 corrects three statements of version 1.0.1."
author: "Michaël Perreault"
date: "2026-12-08"
format: "article"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Can a computer prove that a list is complete?"
---

```{=latex}
\floatplacement{figure}{!ht}
```

DOI of this text: [doi:10.5281/zenodo.24671749](https://doi.org/10.5281/zenodo.24671749) (all versions)

This is an introductory text to the research paper *A machine-checked proof that the 8260 minimal vanishing sums of roots of unity of weight 17 are complete* [Per26b], by the same author. The paper has the proofs and the code. This note has the idea, built up from small pictures. No equations are needed to follow it. It says what the computer checked, what you have to trust, and what the proof does not cover.

# Arrows that cancel

Draw a clock face and mark evenly spaced points on it. Each marked point is a **root of unity**. Draw an arrow of length one from the centre to a marked point. Now take several such arrows, the same arrow may be used more than once, and lay them head to tail, one after the other. If the chain comes back to where it started, the arrows cancel: their total is zero. We call this a **vanishing sum**, and the number of arrows is its **weight**.

Three small examples are in Figure 1. Two arrows pointing in opposite directions cancel. Three arrows spaced a third of a turn apart make a triangle and cancel. Five arrows spaced a fifth of a turn apart make a pentagon and cancel.

![Three ways to cancel: two opposite arrows, three arrows that make a triangle, five arrows that make a pentagon. The green dot is where each chain starts and ends.](figures/fig1_small.png){width=70%}

Some cancellations are made of smaller ones. A sum is **minimal** when no smaller group of its arrows cancels on its own. The triangle is minimal: one arrow never cancels, and any two of its arrows point in different directions without being opposite, so no one or two of its arrows cancel. A triangle with an opposite pair added is not minimal, because the pair already cancels by itself. Two opposite pairs are not minimal either.

Turning the whole picture by a fraction of a full turn, such as a fifth or two fifths, gives the same shape in a new position. We do not count it as a new sum. We say we count **up to rotation**. The paper counts two sums related by a deeper symmetry of the numbers as different, and this text does the same.

Not every weight has a minimal sum. There is none of weight 4, and the paper proves this in Lean. At weight 17 there are many. One of them is easy to draw: seventeen arrows spaced evenly around the clock, which make a regular 17-sided shape. The others are much harder to draw.

# A list we could count but not trust

Which clock faces can a minimal sum use? A sum might use any clock face with any number of marks. A theorem of Mann says that, after a rotation, a minimal sum of weight 17 uses only points of the clock with 510510 marks, that is 2 times 3 times 5 times 7 times 11 times 13 times 17. That is large, but it is a fixed finite clock, so a computer can search it.

Floating point is the usual way a computer handles numbers with decimals. It rounds. Adding the three arrows of a triangle should give exactly zero, but a rounded computation leaves a tiny number that is not zero. A floating point program therefore has to decide that a tiny leftover "counts as zero". It cannot tell a true zero from a very small nonzero number. A list made that way is a good guide, not a proof. The table compares the two ways of adding the three arrows of the triangle.

```{=latex}
\par\ifdim\dimexpr\pagegoal-\pagetotal\relax<14\baselineskip\ifdim\pagetotal>0pt\newpage\fi\fi
```

| | Floating point (rounded numbers) | Exact arithmetic (a proof assistant) |
|:---|:---|:---|
| Total of the three triangle arrows | about 0.0000000000000004 (4.0e-16) | 0 |
| Is it exactly zero? | No, a tiny leftover remains | Yes, exactly |
| What the program must do | Decide that a tiny leftover "counts as zero". It cannot tell a true zero from a very small nonzero number | Nothing: the total is zero or it is not, with no rounding and no tolerance to choose |

: Adding the three arrows of the triangle. The leftover, 4.0e-16, is an illustration computed for this text, not a number from the paper.

The number of minimal sums grows fast with the weight (Figure 2). Up to weight 16 the list has been proved by hand [CDK]. For weights 17 to 21, the authors of [CDK] list the sums, as recipes called types, by a floating point computer program and call their result conjectural.

![Number of minimal sums for each weight, up to rotation, as counted by the search run in the paper (proved exact at weight 17 only). There is none at weight 4. Weight 17, in red, is the one proved here.](figures/fig4_counts.png){width=80%}

In an earlier paper [Per26a] we wrote a new, exact search and found **8260** minimal sums of weight 17, up to rotation. The authors of [CDK] list 51 types for weight 17 and give no count of sums. Written out as sums, those 51 types give 8258 (a count made in [Per26a]), so two sums are missing (Figure 3). Another group, Ward, Daugherty and Ryan, had already reported 8260, as a provisional total, without a proof [WDR].

![The 51 types of Christie, Dykema and Klep, written out as sums, give 8258; the exact search found 8260. The red part is drawn larger than its true share, so that it can be seen.](figures/fig5_8258_8260.png){width=90%}

That earlier paper is a computation. Its answer is checked only by comparing one program with another. Two programs can agree and still be wrong in the same way. The question here is: can we replace that comparison by a proof?

# What "proved by a computer" means

A **proof assistant** is a program in which every step of a proof is written out in a strict language and checked by a very small core, the **kernel**. We used Lean, with its library of mathematics, Mathlib. If the kernel accepts a proof, the statement is true, unless the kernel has a bug or the statement does not say what we meant it to say. The kernel is a small program, so it can be checked carefully.

Lean proofs rest on a few basic assumptions, called **axioms**. The final statement here uses at most the three standard ones. It has no unproved gap (marked `sorry` in Lean) and no shortcut that skips the kernel (`native_decide`).

We wrote the claim in Lean, using only Mathlib. In words: **there are exactly 8260 minimal vanishing sums of weight 17, up to rotation: a list of 8260 exists, each is of weight 17, no two are rotations of one another, and every minimal sum of weight 17, of any order whatsoever, is a rotation of one of them.** This is Theorem 1 of the paper. The claim does not mention our program. It does not assume the sums come from a fixed clock face. That is why the clock of 510510 marks has to be proved to be enough, and it is.

# How the proof goes

The proof has three parts (Figure 4).

![The three parts of the proof.](figures/fig6_pipeline.png){width=38%}

- **Known facts, proved again in Lean.** Six statements, from Mann's theorem, the classification paper [CDK] and our earlier paper [Per26a], say which clock faces can matter and how a cancelling sum splits into smaller pieces. They are proved in Lean from the definitions, not assumed.
- **The search, written in Lean and proved correct.** We rewrote the earlier search as a Lean program and proved two things: it finds only minimal sums, and it finds every minimal sum of a given weight as long as it already holds every minimal sum of each lower weight. Then we ran the argument up from weight 2 to weight 17, each weight resting on the ones below.
- **The run, checked by the kernel.** To use that proof the search must actually be run, and the kernel must check what it produces. The run is cut into small pieces, each small enough to fit in memory. The whole certificate is 458 Lean files. The first full build of the proof, run as 198 build commands, took about 6.2 hours of processor time (6 hours on the clock); the second took about 5.2 hours of processor time. The largest single file needs 14.45 GiB of memory.

The kernel proves, for each weight from 2 to 16 as well, that the list holds only minimal sums and misses none. Only at weight 17 does it also prove that the 8260 sums are pairwise different, which is what makes the **count** exact. So the counts below weight 17 in Figure 2 are those of the search run, in Lean's evaluator (the part of Lean that runs programs) and outside the kernel. Their lists are proved sound and complete, but not proved to be free of repeats, and a sum listed twice would make a count too high. Those counts do agree, to weight 16, with the counts that the types listed in [CDK] give when our earlier paper [Per26a] writes them out as sums.

# What was checked, what you must trust, what is not covered

**Checked by the kernel.** The six known facts, the correctness of the search, and the lists for weights 2 to 17, sound and complete. At weight 17, that the 8260 sums are all different. You do **not** have to trust our search program or the files it generated: the kernel checks them. A reader can also check that the generated list matches the earlier paper's list by its fingerprint, but the theorem does not depend on that.

**What you must trust.** The Lean kernel. The versions of Lean and Mathlib. And the few short definitions and the statement that say what "minimal vanishing sum" and "exactly 8260" mean, quoted in the paper. As a check that they mean what they should, the paper also proves a few sanity facts: the triangle is minimal, two opposite pairs vanish without being minimal, and no minimal sum has weight 4.

**Not covered.** The proof treats weight 17 only for the count, and does not cover weights 18 and above. The number of **types** (the recipes of [CDK]) is 53 at weight 17. It is computed in the earlier paper, outside Lean, and is not part of the theorem. The theorem counts sums up to rotation, not types, because one type does not pin down a sum, and a sum can carry several type labels. And sums related by that deeper symmetry count separately.

The proof also led to a small correction of the earlier paper, which that paper now carries: one hypothesis was missing in the "only if" half of its Lemma 2. No result of that paper depends on it.

# Has this been done before?

A search of Mathlib (commit fc4f59e, one fixed version of the library), of public code on GitHub in Lean and in two other proof assistants, Rocq and Isabelle (30 November 2026), and of the Lean Zulip archive, the forum of the Lean community (to 25 October 2026), found no formalisation of the classification of minimal vanishing sums. A search of the arXiv API, the search interface of the arXiv preprint server (30 November 2026), found no article on a formalisation of it. We make no priority claim: the contribution is the formal proof, not the count. The paper lists the sources, and if a reader knows of earlier work, we will correct the text and give credit.

# Where to go next

- The paper [Per26b], with the Lean files (the lean folder), the comparison scripts and the list of 8260 sums (the code folder), and the instructions to rebuild everything. Licence: MIT for the code, CC BY 4.0 for the text and data.
- The earlier paper [Per26a], and its introductory text [Per26c], for the search itself and the two types of weight 17 that the list of [CDK] lacks.
- The classification by hand up to weight 16 [CDK].

# Acknowledgements {-}

We are grateful to Christie, Dykema and Klep, whose paper *Classifying minimal vanishing sums of roots of unity* [CDK] is the starting point of the classification method used here.

# Use of AI {-}

Claude (Anthropic) was used in November and December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {-}

```{=latex}
\raggedright
```

The full paper, with the proofs, is *A machine-checked proof that the 8260 minimal vanishing sums of roots of unity of weight 17 are complete*, by Michaël Perreault.

DOI: [doi:10.5281/zenodo.24663507](https://doi.org/10.5281/zenodo.24663507)

```{=latex}
\par\ifdim\dimexpr\pagegoal-\pagetotal\relax<15\baselineskip\ifdim\pagetotal>0pt\newpage\fi\fi
```

# References {-}

[CDK] L. Christie, K. J. Dykema, I. Klep, *Classifying minimal vanishing sums of roots of unity*, arXiv:2008.11268 (v2, December 2025), [doi:10.48550/arXiv.2008.11268](https://doi.org/10.48550/arXiv.2008.11268).

[Per26a] M. Perreault, *Missing types in the conjectural classification of minimal vanishing sums of roots of unity of weights 17 to 21*, 2026, Zenodo. [doi:10.5281/zenodo.24562183](https://doi.org/10.5281/zenodo.24562183).

[Per26b] M. Perreault, *A machine-checked proof that the 8260 minimal vanishing sums of roots of unity of weight 17 are complete*, 2026, Zenodo. [doi:10.5281/zenodo.24663507](https://doi.org/10.5281/zenodo.24663507).

[Per26c] M. Perreault, *Which ways of adding up to zero did a list miss? Introductory text to Missing types in the conjectural classification of minimal vanishing sums of roots of unity of weights 17 to 21*, 2026, Zenodo. [doi:10.5281/zenodo.24576582](https://doi.org/10.5281/zenodo.24576582).

[WDR] G. J. Ward, B. W. Daugherty, S. M. Ryan, *Minimal vanishing sums of roots of unity: counts to weight 16, restricted conductor-210 enumerations to weight 27, rational dimension up to seventeen, and bonds of $K_{p,q}$ for the minimal sums of 2pq-th roots*, Zenodo, versions 1.0 (2026-10-19) to 1.5 (2026-10-26), [doi:10.5281/zenodo.23483793](https://doi.org/10.5281/zenodo.23483793).

# Correction (v1.0.2) {#correction}

Versions 1.0 and 1.0.1 of this text made three statements that were not correct, and this version corrects them. First, they said that the list of Christie, Dykema and Klep [CDK] has 8258 sums of weight 17. They said it in three places: in the text ("The list of [CDK] has 8258, so it misses two"), in the caption of Figure 3 and on the blue bar of Figure 3. But the authors of [CDK] list 51 types at weight 17, which are recipes for sums, and give no count of sums. The number 8258 is our own count: it is what those 51 types give when our earlier paper [Per26a] writes them out as sums. The text, the caption and the figure now say so, as the research paper does from its version 1.0.4. Second, they said that the counts below weight 17 "agree with the published counts to weight 16 [CDK]". At those weights too, the authors of [CDK] list types and give no count of sums. The counts that agree are the ones their types give when written out as sums in [Per26a], and the text now says so. Third, they said that "a clean build takes about 6.2 hours of processor time". The build that was timed was not a clean one: it was the first full build of the proof, run as 198 build commands, with one file already built. The text now calls it the first full build and adds the time of the second, as the research paper does from its version 1.0.4. No result of the paper changes. The other changes are small, such as these: the line at the top now gives the DOI of this text, which was left unfilled; the correction of Lemma 2 is described as one that the earlier paper now carries; the memory figure is now 14.45 GiB, where it was 14.4; Ward, Daugherty and Ryan are named; and a few technical terms get a word of explanation.

The terms used here are explained in the sections below.
