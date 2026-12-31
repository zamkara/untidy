# Repeating the test

Make a folder with:

- `repo/`: a clone of https://github.com/jenna-russell/storyscope
- `untidy/`: the folder `skills/untidy` of this repository
- `stories_dev.parquet`: the prompts, published with StoryScope (see its `data/README.md`)
- `empty/`: an empty folder, where the reader runs
- the scripts from here

You need Python with `pandas`, `pyarrow` and `xgboost`, and the command-line agents `claude` and `codex`, signed in. Every story and every reading is a paid request.

```sh
python3 write.py stories without claude 626 2207
python3 write.py stories with claude 626 2207
READER=claude-sonnet-5-6 python3 annotate.py answers stories/*.txt
python3 score.py answers
```

`score.py` prints the margin, ln(p / (1 - p)), for each story. `margins.csv` holds the results reported in the README, and `core.py` compares stories on the thirty core features.
