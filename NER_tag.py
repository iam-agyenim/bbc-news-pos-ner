import spacy
import pandas as pd
from spacy import displacy

nlp = spacy.load("en_core_web_sm")

def Ner_tagging(data):

    text = " ".join(data["Cleaned_stopwords"].astype(str))

    spacy_doc = nlp(text)

    ner_list = [(ent.text, ent.label_) for ent in spacy_doc.ents]
    

    html = displacy.render(spacy_doc, style="ent", page=True)

    with open("bbc_news.html", "w", encoding="utf-8") as f:
        f.write(html)

    return ner_df