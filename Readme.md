# BBC News: POS tagging and named entities

A small NLP pipeline on BBC News **headlines**: it cleans them with NLTK,
then uses spaCy to tag parts of speech and find named entities (people,
places, organisations), and saves a colour-coded entity view as HTML.

The repo includes the input data (`bbc_news.csv`, 1,000 BBC RSS items dated
November 2021 to April 2023, with title, date, link and description) and the HTML it produced
(`bbc_news.html`).

`TODO(you):` say which course or tutorial this was for, and where
`bbc_news.csv` came from.

## Pipeline

| Step | File | What it does |
|---|---|---|
| Clean | `processed_text.py` | lowercase the `title` column, remove punctuation, remove NLTK English stopwords (but keep "not"), tokenise, lemmatise with WordNet |
| Entities | `NER_tag.py` | join all cleaned titles into one text, run spaCy `en_core_web_sm`, write `bbc_news.html` with displaCy |
| POS tags | `POS_tag.py` | join the lemmatised tokens, run spaCy, build a table of token and part of speech |
| Run all | `main.py` | asks for the CSV file name, runs the three steps, prints the first rows |

The models are spaCy's small English pipeline (`en_core_web_sm`), not
transformer models.

## Run it

```bash
pip install pandas nltk spacy
python -m spacy download en_core_web_sm
python main.py        # then type: bbc_news.csv
```

## Known problems

- **`main.py` crashes after writing the HTML.** `Ner_tagging` builds
  `ner_list` but returns `ner_df`, which is never defined, so Python raises
  a `NameError`. Building a DataFrame from `ner_list` and returning it
  would fix it.
- **Entities are found on lowercased text with stopwords removed.** spaCy's
  entity model relies on capital letters and on the small words around a
  name, so "liz truss brief world reacts uk political turmoil" gives it much
  less to work with than the original headline. Running NER on the raw
  `title` would likely find more and better entities.
  `TODO(you):` if you compare the two, put the counts here.
- All headlines are joined into one long string, so entities can be read
  across the boundary between two headlines.
- POS tags are assigned to lemmas without stopwords, not to real sentences,
  so many tags are guesses (for example a verb lemma tagged as a noun).
- `POS_tag.py` grows a DataFrame one row at a time with `pd.concat`,
  which gets slow on large inputs.

`TODO(you):` if you used AI coding assistants on this, add the line "Built with help from AI coding assistants."
