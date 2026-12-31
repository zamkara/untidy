# What was measured

Source: Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer, John Wieting, *StoryScope: Investigating idiosyncrasies in AI fiction*, COLM 2026, https://arxiv.org/abs/2604.03136 (v6). 10,272 prompts, each written by one human author and by Claude Sonnet 4.6, DeepSeek V3.2, Gemini 3 Flash, GPT-5.4 and Kimi K2.5. The human stories come from published English-language anthologies.

These are averages over fiction. They describe habits, not quality, and no single one of them proves who wrote a text.

## The 30 core features (Table 16 of the paper)

Scales run from 1 to 5 unless noted. Percentages are how often the choice was made.

| | Human | Models |
| --- | --- | --- |
| **Models do more: explaining** | | |
| Says its themes or morals openly | 3.28 | 3.94 |
| Weight of moral or philosophical questions | 3.26 | 3.68 |
| Everything serves one theme | 4.41 | 4.74 |
| Narrator comments on the theme | 52% | 77% |
| Dialogue used for philosophical debate | 34% | 59% |
| References only as vague echoes | 50% | 72% |
| **Models do more: body and senses** | | |
| Feelings shown mainly through the body or metaphor | 38% | 81% |
| Setting mirrors the inner state | 3.58 | 4.07 |
| Nature and environment | 2.83 | 3.21 |
| Smell among the main senses | 57% | 82% |
| Density of sensory description | 3.66 | 3.93 |
| Depth of access to inner life | 3.67 | 3.93 |
| **Models do more: a straight line** | | |
| One unbroken causal chain | 3.92 | 4.20 |
| Detail of physical space (ordinal) | 2.27 | 2.53 |
| Outcome decided by the main person's choice | 46% | 69% |
| Main person introduced by outside description | 30% | 52% |
| No subplots | 57% | 79% |
| Resolved by inner understanding or acceptance | 27% | 47% |
| Opening fixes the place (ordinal) | 2.12 | 2.33 |
| Time spent on people before the trouble starts | 2.76 | 2.99 |
| **Humans do more** | | |
| Names specific texts or authors | 47% | 24% |
| Mixes named and implied references | 37% | 16% |
| Breaks the fourth wall (ordinal) | 0.67 | 0.39 |
| Speaks to the reader (ordinal) | 0.28 | 0.07 |
| A surprise changes what came before | 3.28 | 2.95 |
| Jumps in time | 2.40 | 2.12 |
| Jumps in time used to hold something back | 1.96 | 1.68 |
| Flashbacks and flash-forwards | 2.58 | 2.31 |
| Number of places (ordinal) | 1.34 | 1.08 |
| Share of dialogue | 2.95 | 2.70 |
| Subplots that echo the theme | 42% | 21% |
| Main person morally mixed | 59% | 38% |
| Feelings named with the plain word | 29% | 8% |

There are 33 rows for 30 features because three of them count on both sides.

Read the human column twice. Humans, too, often explain, often tell in order, and more than half write no subplot. The difference is that they do not all do it at once. Their stories are also rarer: the human one was the most unusual of the six for a prompt 57.8% of the time, where chance is 16.7%.

## Habits by model

From section 5 and Table 17 of the paper. Where marked *, counted from the feature table the authors published (`storyscope_features.parquet`), not printed in the paper.

- **Claude**: tension rises less than in any other source; the most even voice; honours conventions rather than breaking them (62%); epilogues; few dreams. Long aftermath in 60% (human 15%)*. The main person grows in 80% (human 43%)*. Expectations are set up and then met in 81% (human 53%)*. Code-switching between registers in 7% (human 56%)*. If you are Claude: let something get worse than is comfortable, let the voice slip, and stop early.
- **GPT**: gossip and rumour as a motor (64%); looking back from years later; large casts; reconciliations left half done.
- **Gemini**: outside description, the tidiest endings, long aftermaths, bleak places (88%).
- **DeepSeek**: puts the important background first.
- **Kimi**: few habits of its own; the middle of what models do. It begins in the middle of an action.

## Do not turn the table around

Raising every human row and lowering every model row gives a text nobody would write. The table tells you where your defaults are. The material tells you which of them to leave.
