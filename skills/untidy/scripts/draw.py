#!/usr/bin/env python3
"""Draws a card of decisions for one text. Python 3.8 or later, nothing to install, no network.

    python3 draw.py                 a story
    python3 draw.py --article       an article, essay or case study
    python3 draw.py --seed 42       the same card again
    python3 draw.py --seed 42 --again opening,end    those lines anew, the rest as before

The chances for a story are how often the human authors in StoryScope (Russell et al., 2026) made each choice, counted from the
feature table they published. The chances for an article are even: nobody has measured those.
"""
import argparse
import random

STORY = {
    "main person enters": [(39, "doing something"), (30, "described from outside"), (19, "through a thought"), (10, "speaking"), (2, "through what others say about them")],
    "frame": [(48, "from the earliest event"), (29, "told looking back, or inside a frame"), (22, "in the middle, the background comes later")],
    "time": [(59, "in order, hardly a flashback"), (36, "in order, with many steps back"), (5, "broken up")],
    "second line": [(60, "none"), (36, "one or two small ones"), (3, "several, woven together")],
    "decides the outcome": [(46, "the main person's choice"), (32, "choice and chance"), (22, "somebody or something else")],
    "how it ends for them": [(28, "badly, and it cannot be undone"), (27, "they understand or accept something"), (19, "it stays open"), (18, "somebody or something steps in"), (9, "half of it is solved")],
    "what changes in them": [(44, "they grow"), (28, "nothing much"), (16, "a part"), (13, "they get worse")],
    "how the text sees them": [(58, "mixed, and it does not settle it"), (30, "on their side"), (9, "a flaw that costs them"), (3, "against them")],
    "feelings": [(39, "through the body or an image"), (33, "only through what they do"), (29, "with the plain word")],
    "narrator on the theme": [(52, "a remark at most"), (48, "silent")],
    "expectations": [(53, "set up and met"), (41, "set up and broken"), (6, "none set up")],
    "tone": [(40, "earnest"), (37, "wry"), (12, "dark"), (9, "cool, from a distance"), (2, "changing")],
    "references": [(50, "echoes only"), (36, "echoes and some real names"), (9, "real names"), (5, "none")],
    "the reader": [(77, "not spoken to"), (18, "spoken to now and then"), (5, "spoken to throughout")],
    "after the climax": [(73, "a short scene"), (15, "several scenes, or years later"), (13, "nothing")],
}

ARTICLE = {
    "opening": [(1, "the result, in plain numbers"), (1, "the question the reader has"), (1, "the moment something went wrong"), (1, "one small concrete detail"), (1, "what other people do instead"), (1, "what this text will not cover")],
    "order": [(1, "by question"), (1, "backwards from how it is today"), (1, "as it happened"), (1, "the hardest part first"), (1, "part by part, as in a manual")],
    "beside the main line": [(1, "nothing"), (1, "one detour that does not serve the point"), (1, "a second subject that returns once")],
    "what decided things": [(1, "a choice"), (1, "a limit: time, money, a rule"), (1, "somebody else"), (1, "chance, or a mistake")],
    "still wrong or open": [(1, "said where it belongs, in the middle"), (1, "a section of its own"), (1, "said first")],
    "the writer": [(1, "hardly there"), (1, "there, with opinions"), (1, "there, and doubting one of them")],
    "the reader": [(1, "not spoken to"), (1, "spoken to now and then"), (1, "expected to disagree")],
    "tone": [(1, "dry"), (1, "wry"), (1, "plain and warm"), (1, "strict")],
    "sections": [(1, "few and long"), (1, "very uneven"), (1, "none, only paragraphs"), (1, "many and short")],
    "end": [(1, "the last fact"), (1, "an open question that is really open"), (1, "where to get it, or what to run"), (1, "a limit of the text"), (1, "in the middle of the work, as it stands")],
}


def draw(table, seed, again=()):
    """Every line has its own chance, so that a new draw of one leaves the others as they are."""
    card = {}
    for name, choices in table.items():
        chance = random.Random(f"{seed} {name}{' again' if name in again else ''}")
        card[name] = chance.choices([text for _, text in choices], [weight for weight, _ in choices])[0]
    return card


def main():
    options = argparse.ArgumentParser(description="Draws a card of decisions for one text.")
    options.add_argument("--article", action="store_true")
    options.add_argument("--seed", type=int)
    options.add_argument("--again", default="", help="names of lines, with commas")
    asked = options.parse_args()
    table = ARTICLE if asked.article else STORY
    seed = random.SystemRandom().randrange(10000) if asked.seed is None else asked.seed
    again = [name.strip() for name in asked.again.split(",") if name.strip()]
    unknown = [name for name in again if name not in table]
    if unknown:
        options.error(f"no such line: {', '.join(unknown)}. There are: {', '.join(table)}")
    print(f"seed {seed}")
    for name, choice in draw(table, seed, again).items():
        print(f"{name}: {choice}")


if __name__ == "__main__":
    main()
