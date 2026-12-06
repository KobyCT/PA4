"""Clickable passage and an accessible table rendered from a DataFrame."""

from html import escape
import re

import streamlit as st

from script import export_to_csv


def build_results_html(passage, df):
    # Match original surface forms, longest first so expressions win overlaps.
    targets = {}
    for index, row in df.reset_index(drop=True).iterrows():
        forms = row.get("forms", [])
        if not isinstance(forms, list):
            forms = []
        for form in [row["word"], *forms]:
            if isinstance(form, str) and form.strip():
                targets.setdefault(form.strip().casefold(), index)

    pieces, cursor = [], 0
    if targets:
        alternatives = "|".join(re.escape(s) for s in sorted(targets, key=len, reverse=True))
        pattern = re.compile(r"(?<!\w)(?:" + alternatives + r")(?!\w)", re.IGNORECASE)
        for match in pattern.finditer(passage):
            index = targets[match.group().casefold()]
            pieces.append(escape(passage[cursor:match.start()]))
            pieces.append(
                f'<a class="vocab-word" href="#vocab-row-{index}" '
                f'aria-label="See definition of {escape(match.group(), quote=True)}">'
                f'{escape(match.group())}</a>'
            )
            cursor = match.end()
    pieces.append(escape(passage[cursor:]))

    table = df[["word", "cefr", "meaning", "example"]].rename(columns={
        "word": "Word", "cefr": "CEFR level", "meaning": "Meaning", "example": "Example",
    }).to_html(index=False, escape=True, border=0, classes="vocab-table")
    # pandas emits one opening <tr> for the header, then one per data row.
    row_number = -1

    def add_target(match):
        nonlocal row_number
        row_number += 1
        if row_number == 0:
            return match.group()
        return f'<tr id="vocab-row-{row_number - 1}" tabindex="-1">'

    table = re.sub(r"<tr(?:\s[^>]*)?>", add_target, table)
    return """
    <style>
      .vocab-passage {white-space:pre-wrap; line-height:2.1; padding:1.4rem;
        border:1px solid #94a3b855; border-radius:14px; font-size:1.05rem;}
      .vocab-word {background:#fef08a; color:#172554 !important; padding:2px 4px;
        border-radius:4px; text-decoration:none !important; border-bottom:2px solid #ca8a04;}
      .vocab-word:hover,.vocab-word:focus {background:#fde047; outline:2px solid #2563eb;}
      .vocab-table {width:100%; border-collapse:collapse; font-size:.95rem;}
      .vocab-table th {text-align:left; padding:14px; border-bottom:2px solid #94a3b866;}
      .vocab-table td {padding:16px 14px; border-bottom:1px solid #94a3b844; vertical-align:top;}
      .vocab-table td:first-child {font-weight:650; min-width:110px;}
      .vocab-table td:nth-child(2) {white-space:nowrap;}
      .vocab-table tr {scroll-margin-top:100px;}
      .vocab-table tr:target {background:#dbeafe; color:#172554; outline:2px solid #2563eb;}
      .vocab-table-wrap {overflow-x:auto; margin-top:1rem;}
    </style>
    <h3>Read &amp; explore</h3>
    <p>Click a highlighted word to jump to its definition below.</p>
    <div class="vocab-passage">""" + "".join(pieces) + """</div>
    <h3 style="margin-top:2rem">Vocabulary</h3>
    <div class="vocab-table-wrap">""" + table + "</div>"


def render_results(passage, df):
    if df.empty:
        st.info("No vocabulary matched B1+ CEFR level. Try a different passage.")
        return
    st.caption(f"{len(df)} vocabulary items · CEFR levels are estimates")
    st.html(build_results_html(passage, df))
    st.download_button("Download vocabulary CSV",export_to_csv(df[["word", "cefr", "meaning", "example"]]).encode("utf-8-sig"),file_name="vocabulary.csv", mime="text/csv",)
