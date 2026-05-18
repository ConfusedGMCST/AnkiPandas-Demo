import matplotlib

matplotlib.use('QtAgg') #necessary for the AnkiPandas library

import matplotlib.pyplot as plt
from ankipandas import Collection #all your decks and stuff stored locally inside your anki

col = Collection()
col.cards.hist(column="creps", by="cdeck")

cards = col.cards.merge_notes()
selection = cards[cards.has_tag("Jlab")] #Tags can be found in the browse menu on Anki
selection["cdeck"].value_counts().plot.pie()

plt.show() 
