## CSV Joiner

Samler data fra to forskellige CSV-filer i samme fil ved at matche indholdet i to kolonner.

# setup

list_file = 'list.csv' 
key_file = 'key.csv' 
keyword_col_idx = 0  # Index of the column in key.csv where the keywords are stored
list_search_col_idx = 1  # Index of the column in list.csv to be searched
output_file = 'updated.csv'