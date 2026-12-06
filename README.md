# VocabLens

## Run on Windows

From C:\PA4, use the same virtual environment for installing and running:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If starting from scratch, create the environment first with `python -m venv .venv`.
Put your key in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your-new-key"
```

Keep the actual key private. The included example file has no working key.
Change the default YOUR NAME in app.py before submitting. The sidebar also lets
you enter your name. The model is configured as MODEL in script.py.

## Files

- app.py: Streamlit input, settings, session state, and useful error messages.
- script.py: analyze_passage, filter_data_frame, and export_to_csv.
- ui.py: highlighted passage, clickable table rows, CSV download.
- requirements.txt: dependencies.
- filtered_words.csv: your previous sample export, kept as a reference.

## Behavior

Words are selected when CEFR is estimated B1/B2/C1/C2 OR frequency is below the
threshold. Frequency uses wordfreq's Zipf scores. A score of zero means missing
from its dataset, not verified rarity, and is included as potentially uncommon.
Phrase scores are approximate. CEFR and English meanings are model-generated.

`analyze_passage(passage, api_key)` returns a DataFrame. The hidden forms column
records original spellings so “clamped” can link to “clamp”.
`filter_data_frame(df, "B1")` does CEFR-only filtering; supplying a third argument
adds the OR frequency rule. `export_to_csv(df, filename)` writes a local CSV;
omitting filename returns CSV text for the browser download.

The native Streamlit text area cannot contain clickable highlights. Edit there,
then use the highlighted copy below it. The results are a pandas DataFrame
rendered as an HTML table; native st.dataframe has no reliable row anchors.
Clicking an expression jumps to and outlines its table row. Contiguous expressions
are supported; separated parts of a phrasal verb are not joined in the display.
Output text is escaped, and no custom JavaScript is used.

Changing the threshold refilters existing results without another API request.
Changing the passage requires pressing Find vocabulary again. Try demo uses
sample data and requires no key. An API request sends the passage to Google.

## Deploy

Commit these source files to GitHub, excluding .venv and secrets.toml. Select
app.py in Streamlit Community Cloud and set GEMINI_API_KEY in its Secrets settings.
The same source supports local and hosted runs.
