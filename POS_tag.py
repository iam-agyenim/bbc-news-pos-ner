import spacy
import pandas as pd

nlp = spacy.load("en_core_web_sm")

def pos_tagging(tokenized_list):

    # flatten list of lists into single sentence
    text = " ".join([" ".join(tokens) for tokens in tokenized_list])

    spacy_doc = nlp(text)

    pos_df = pd.DataFrame(columns=['token', 'pos_tag'])

    for token in spacy_doc:
        pos_df = pd.concat(
            [pos_df, pd.DataFrame.from_records([{
                'token': token.text,
                'pos_tag': token.pos_
            }])],
            ignore_index=True
        )

    return pos_df