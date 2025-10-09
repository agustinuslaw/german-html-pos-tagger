# german-html-pos-tagger
German Noun Case + Part of Speech tagger for my Anki sentence mining purposes. 

Structure was copy pasted from vocabulary-builder-py so it is a bit messy.

## Setup

```
cd {root project}
py -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
```

## Usage 

Execute `py -m src.main 'Samuel Alden Thorn, nimmst du freiwillig deine Pflichten als einer von Earths Bezeugten an und erfüllst damit einen Teil der Schuld deines Planeten gegenüber Artona?'`

## Testing

Execute `py -m unittest test.main.TestMain.test_spec`