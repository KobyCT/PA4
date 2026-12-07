# Vocabmeaning

## Files

- app.py: Streamlit input, settings, session state, and useful error messages.
- script.py: analyze_passage, filter_data_frame, and export_to_csv.
- ui.py: highlighted passage, clickable table rows, CSV download.
- requirements.txt: dependencies.

## Behavior

Words are selected when CEFR is estimated B1/B2/C1/C2. CEFR and English meanings are model-generated.
The program will show the words that have CEFR level above B1 and show their meaning.

`analyze_passage(passage, api_key)` returns a DataFrame. The hidden forms column
records original spellings so “clamped” can link to “clamp”.
`filter_data_frame(df, "B1")` does CEFR-only filtering; supplying a third argument
adds the OR frequency rule. `export_to_csv(df, filename)` writes a local CSV;
omitting filename returns CSV text for the browser download.
