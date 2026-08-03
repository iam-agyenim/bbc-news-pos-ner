from processed_text import processed_text
from NER_tag import Ner_tagging
from POS_tag import pos_tagging
import pandas as pd

file_name = input("Enter file name: ")
load_file = pd.read_csv(file_name)

processed_data = processed_text(load_file)

N_tags = Ner_tagging(processed_data)

P_tags = pos_tagging(processed_data["lemmatized_words"])

print(N_tags.head())
print(P_tags.head())