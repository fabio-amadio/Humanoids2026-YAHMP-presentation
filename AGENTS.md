# Repository Guidelines

## Humanoids 2026 talk

This repository contains the YAHMP conference presentation, *What Matters in Humanoid General Motion Tracking? An Empirical Study*, by Fabio Amadio and Enrico Mingo Hoffman. The slot is **10 minutes total: 8 minutes for the talk and 2 minutes for questions**. Rehearse with the actual clips and transitions. Choose the slide count according to the argument and pacing.

## Narrative and timing

- Reach the research question within about one minute. Define general motion tracking, then explain why comparing complete pipelines makes it difficult to isolate individual design choices.
- Use the colored YAHMP pipeline figure to explain the experimental logic. Identify the nominal configuration, what varies one factor at a time, and how the policies are evaluated.
- Give results and interpretation the most time. Select the comparisons that answer the research question. Use readable plots or compact tables, highlight the values the audience should inspect, and explain what they mean as you present them.
- Give each video a purpose. Distinguish evidence of nominal zero-shot deployment from hardware comparisons of hand-force randomization and actuation. Count playback in the rehearsal time.
- Close with the main findings and their scope. Reserve implementation details and secondary comparisons for discussion as appropriate.

Adapted from Ameen, Praharaj, and Menon's [short conference presentation guide](https://pmc.ncbi.nlm.nih.gov/articles/PMC9896115/).

## Scientific and visual style

Use the [conference paper](sources/What_Matters_in_Humanoid_Motion_Tracking_.pdf) as the source for claims, values, and terminology. Distinguish controlled ablations from the TWIST2 pipeline comparison, measured hardware results from qualitative demonstrations, and observations from interpretations. Write concise American English and preserve official names.

Use plain syntax in slide text and speaker notes. Let sentence length, structure, and paragraph order follow the scientific reasoning. Avoid repetition, tautologies, circular explanations, and summaries that add no information. Keep claims specific and proportional to the evidence. Avoid promotional language, inflated novelty, dramatic or literary phrasing, and unnecessary abstraction.

Avoid formulaic paragraph structures, forced contrasts, balanced clauses, repeated groups of three, and excessive enumeration. Use transitions only when they clarify a logical relationship. Phrases like “This highlights the importance of” and “This opens new avenues” rarely add information. State the result or implication directly. Use a rhetorical contrast only when the distinction is scientifically necessary.

Use punctuation sparingly. Avoid overusing em dashes, semicolons, colons, or parenthetical asides. Avoid stylistic fragments, unnecessary quotation marks, excessive hyphenation, and invented compound terms. Add headings only where the structure warrants them or the author requests them.

Use one short title per slide, with room for the result it introduces. Keep the established typography and 16:9 layout. Place captions beneath figures and the slide number in the lower-right margin. Keep citations in the HTML alongside the relevant slides unless an on-slide attribution is needed.

## Editing and verification

Edit `presentation.html` directly. Shared styles and playback behavior live in `style.css` and `navigation.js`. Keep presentation assets in `media/` and preserve the originals in `sources/`. Preview in Chrome and check navigation, video playback and pause on exit, and static posters in print preview. Keep the deck build-free. Generate a PDF only when requested.
