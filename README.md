# untidy

A skill for writing agents. It changes how a text is built: what is told, in which order, how much is explained and how it ends. It does not give you a list of forbidden words.

Language models tell things in the same tidy way: one line of events, every cause explained, a lesson at the end. In [StoryScope](https://arxiv.org/abs/2604.03136) (Russell et al., COLM 2026) a classifier that saw nothing of the style still told stories by models from stories by people with 93.2% macro-F1. So this skill lets the agent take stock of the material, draws the structure by chance with the odds that human authors have in that data, and has the draft read again as a stranger would.

## Install

```sh
npx skills add zamkara/untidy
```

It is a plain folder in the [Agent Skills](https://agentskills.io) format. Without the installer, copy `skills/untidy` to `~/.claude/skills/untidy` for Claude Code, or to `~/.agents/skills/untidy` for Codex and Antigravity. `scripts/draw.py` needs Python 3 and nothing else.

Then ask for a story, an article or a case study, or for a review of one: "use untidy to rewrite this article".

## Test

Thirteen prompts from the hundred that StoryScope set aside for finding its questions (the published classifier was not trained on them), two writers, once with and once without the skill. Another model (Claude Sonnet 5.6) answered the questions of the paper about each story, and the classifier of the authors gave the margin. Above zero it takes the writer for a person.

| Writer | Without | With | Human side without | Human side with | Pairs that got better | p |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Opus 5.6 | 2.3 | 7.0 | 10 of 13 | 13 of 13 | 8 of 13 | 0.014 |
| gpt-6.2-sol (Codex) | 5.4 | 8.1 | 12 of 13 | 13 of 13 | 8 of 13 | 0.027 |

Every pair is in [`test/margins.csv`](test/margins.csv). What to know before you quote this:

- Six prompts were planned. Seven were added after the first result was seen, which makes the p-values (permutation over pairs, two-sided) friendlier than they should be.
- In 5 of 13 pairs the story with the skill scored worse, for each writer.
- New models often pass this classifier without any help. It was trained on models from before April 2026.
- A second reader (Codex) agreed on the side in 10 of 12 stories, but the margins correlate at only 0.46.
- A high margin does not mean a good story. Nobody measured that.
- The study and the test are about short fiction in English. The advice for articles is a translation, and nothing about it has been measured.

The stories are not in this repository, because their prompts come from the books in the study. The scripts are, in `test/`. They run in a folder that holds a clone of [StoryScope](https://github.com/jenna-russell/storyscope) as `repo/` and this skill as `untidy/`.

## What it is not for

It is not a way to pass for a person. When somebody asks whether a model wrote a text, the answer should be true, and the skill says so. It also forbids inventing memories, people or doubts to look human.

## Credit

The numbers come from StoryScope by Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer and John Wieting: the paper (CC0) and its published feature table and code (MIT). The authors have nothing to do with this skill. See [NOTICE](NOTICE).

MIT licence.
