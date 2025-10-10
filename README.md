# spacy-html-pos-tagger

Python Spacy Noun Case + Part of Speech tagger for my Anki sentence mining purposes.

Structure was copy pasted from my `vocabulary-builder-py` so it is a bit messy.

## Setup

All the setup is for Windows OS. For Linux adaptations are needed.

The `requirements.txt` alredy includes Spacy german and english corpus.

For powershell terminal use `activate.ps1`.

```sh
cd {root project}
py -m venv venv
. venv\Scripts\activate.ps1
pip install -r requirements.txt
```

To add more languages:

```sh
python -m spacy download es_core_news_sm
```

To add more `spacy` language model aliases in `main.py`:

```py
LANG_ALIASES = {
    "de": "de_core_news_sm",
    "en": "en_core_web_sm",
    "es": "s_core_news_sm"
}
```

## Usage

Execute:

```sh
py -m src.main --lang de_core_news_sm 'Samuel Alden Thorn, nimmst du freiwillig deine Pflichten als einer von Earths Bezeugten an und erfüllst damit einen Teil der Schuld deines Planeten gegenüber Artona?'
```

Alternatively execute the runner script:

```sh
bin/pos --lang de_core_news_sm 'Samuel Alden Thorn, nimmst du freiwillig deine Pflichten als einer von Earths Bezeugten an und erfüllst damit einen Teil der Schuld deines Planeten gegenüber Artona?'
```

Which outputs html with custom tag:

```html
<pos class="nom">Samuel Alden Thorn</pos>, <pos class="verb">nimmst</pos>
<pos class="pron">du</pos> <pos class="adv">freiwillig</pos>
<pos class="adj">deine</pos> <pos class="acc">Pflichten</pos>
<pos class="adp">als</pos> <pos class="pron">einer</pos>
<pos class="adp">von</pos> <pos class="gen">Earths</pos>
<pos class="dat">Bezeugten</pos> <pos class="adp">an</pos>
<pos class="cconj">und</pos> <pos class="verb">erfüllst</pos>
<pos class="adv">damit</pos> <pos class="acc">einen Teil</pos>
<pos class="gen">der Schuld deines Planeten</pos>
<pos class="adp">gegenüber</pos> <pos class="dat">Artona</pos>?
```

## Easy Terminal Use

To run from your terminal easily:

- copy `bin` to `$env:LOCALAPPDATA`
- add `$env:LOCALAPPDATA\bin` to your user `PATH`
- you can now use it directly `depos Der Satz von Bayes ist ein mathematischer Satz aus der Wahrscheinlichkeitstheorie, der die Berechnung bedingter Wahrscheinlichkeiten beschreibt`
- append `| clip` pipe to copy to your clipboard

## Testing

Execute `py -m unittest test.main.TestMain.test_spec`
