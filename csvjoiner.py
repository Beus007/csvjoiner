import pandas as pd

list_file = 'list.csv'
key_file = 'key.csv'
keyword_col_idx = 0  # Index of the column in key.csv where the keywords are stored
list_search_col_idx = 1  # Index of the column in list.csv to be searched
output_file = 'updated.csv'

def search_and_copy_by_index(list_file, key_file, keyword_col_idx, list_search_col_idx, output_file):
    # Load CSV files into pandas dataframes
    list_df = pd.read_csv(list_file, sep=';')  # User's list.csv
    key_df = pd.read_csv(key_file, sep=';')    # User's key.csv

    # Use column indices instead of names
    keyword_column = key_df.columns[keyword_col_idx]
    list_search_column = list_df.columns[list_search_col_idx]

    # Ensure all columns in list_df can accept mixed types (e.g., strings, numbers)
    for col in key_df.columns:
        if col not in list_df.columns:
            list_df[col] = None  # Add missing columns
        list_df[col] = list_df[col].astype(object)  # Cast to object type to allow mixed data

    # Iterate over each row in the list.csv file and search for the corresponding keyword in key.csv
    for idx, list_row in list_df.iterrows():
        search_value = list_row[list_search_column]

        # Search for the search_value in the keyword_column of the key_df
        matched_row = key_df[key_df[keyword_column] == search_value]

        if not matched_row.empty:
            # If a match is found, append the row from key_df to the list_df in new columns
            for col in key_df.columns:
                list_df.at[idx, col] = matched_row.iloc[0][col]
        else:
            # If no match is found, clear the corresponding cells (optional)
            for col in key_df.columns:
                list_df.at[idx, col] = None

    # Save the updated DataFrame to updated.csv
    list_df.to_csv(output_file, sep=';', index=False)
    print(f"Updated data has been saved to {output_file}")

search_and_copy_by_index(list_file, key_file, keyword_col_idx, list_search_col_idx, output_file)