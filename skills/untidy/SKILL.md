---
name: untidy
description: Plan and revise the structure of stories, articles, essays and case studies so they are not built the way language models build them by default. Use when writing or rewriting any longer prose, when a text "sounds like AI" although its wording is fine, or when asked to review a draft for that. Based on the measurements in StoryScope (Russell et al., 2026). It changes what is told, in which order and how much is explained. It is not a list of banned words.
license: MIT
---

# Untidy

Language models tell things in the same tidy way: one line of events, every cause explained, a lesson at the end. Changing words does not change that. In StoryScope (Russell et al., COLM 2026, arXiv:2604.03136) a classifier that saw no style at all told human stories from model stories with 93.2% macro-F1, and after the clichés had been edited out it still reached 93.9%, against 95.5% before.

So decide the structure first, and write second. If you were given a finished draft, go back to its outline. Do not polish sentences.

## Rules that always hold

1. **Never invent to look human.** In non-fiction, no made-up memory, person, quote, number, failure or feeling. If the material has no scene, ask for one or do without.
2. **Do not hide who wrote it.** This skill is for better writing. Somebody who asks whether a model wrote the text gets the true answer.
3. **There is no better set of moves.** Human stories in the study are spread out, model stories sit together. A text with every human trait at once is a new mould, and so are ten texts with the same clever opening.
4. Facts, sources and the wishes of the person you write for come before this skill.

## Step 1: Take stock

Write down, for yourself:

- What happened, with dates, names, places, titles, amounts.
- What does **not** fit: the detour, the thing nobody solved, the person who disagreed, the part that was luck.
- What the reader could work out without you.

The second list is the one models leave out. If it is empty, look again or ask.

## Step 2: Draw the card

Do not choose the structure by taste. Your taste is the problem: the first version of this skill let the model choose, and three stories out of three began and ended with a line of talk. Among the human authors one in ten brought the main person in that way.

Run this, and keep the seed:

```bash
python3 scripts/draw.py            # a story
python3 scripts/draw.py --article  # an article, essay or case study
```

The chances in it are how often human authors made each choice. If you cannot run it, throw a die for each line of the tables in the file.

Then go through the card with the list from step 1:

- **The material may refuse.** When a line would need something untrue, or goes against what the person asked for, draw it again: `--seed 42 --again "opening,end"`. When that fails too, take what the material gives. Write down which lines you refused and why. More than four refusals mean that you are arguing with the card.
- **"I would do it better another way" is no reason to refuse.**
- A line that lands on a model's habit stays. Human authors do those things as well.

For the numbers behind the lines, and your own habits by model, read `references/features.md`.
For articles, case studies and essays, read `references/articles.md` as well. Those rules are translated from fiction and have not been measured by the authors.

## Step 3: Write

- Follow the card. When you notice you are tying a loose end that the card leaves open, stop.
- Give some parts much more room than others. Even length is a sign of an outline, not of interest.
- Let people talk about the thing at hand, past each other, and be funny if they are. Do not let them discuss the theme.
- When you wrote an image for a feeling, ask whether the plain word does it. Keep few images. Do not extend one through the text.

## Step 4: Read it as a stranger

Go through the draft with only these questions, and change the text where the answer is yes:

1. Is there a sentence that says what it all meant? Delete it. Then delete the one before it if it was only leading there.
2. Could the last paragraph go? Take it away and see whether anything is missing.
3. Does every part serve the same point? Put back something true that does not.
4. Does everything happen in the order it happened, for no reason?
5. Is a real thing hinted at that has a name? Name it, if it is true.
6. Is the main person, or the project, always right?
7. Did you follow the card, or slide back? Compare line by line.
8. Look at the first and the last sentence alone. Is it a trick you would use again next time: a line of talk, a short punch, a question, an echo of the beginning? Then write the plain one.

If you can, give the text **without the card** to another reader or model and ask: "What is the message, and in which sentence is it said?" When they can point at a sentence, it is over-explained.

## Reviewing somebody's draft

Do not rewrite it. Fill in the card from the draft as it is, using the names in `scripts/draw.py`. Compare it with the habits in `references/features.md`, and say for the two or three that cost the most what in the material could replace them.
