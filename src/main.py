"""
German POS Tagger with HTML Output

A Python program that tags German text with part-of-speech (POS) and grammatical case markers,
converting it to HTML format for language learning applications (e.g., Anki cards).

SPECIFICATION:
==============

INPUT:
    „Übertreib es nicht", sagte Keiko scharf. „Der Gloss ist nicht perfekt."

OUTPUT:
    "<pos class="verb">Übertreib</pos> <pos class="pron">es</pos> nicht" <pos class="verb">sagte</pos>
    <pos class="nom">Keiko</pos> <pos class="adv">scharf</pos> "<pos class="nom">Der Glanz</pos>
    <pos class="verb">ist</pos> nicht <pos class="adj">perfekt</pos>"

RULES:
------

1. SHORT NAMES FOR NOUN-CASES AND PARTS-OF-SPEECH:
    Use the following short names:
    - noun: noun
    - nom: nominative
    - acc: accusative
    - dat: dative
    - gen: genitive
    - verb: verb
    - adv: adverb
    - sconj: subordinating conjunction
    - cconj: coordinating conjunction
    - adp: adposition (preposition/postposition)
    - adj: adjective
    - pron: pronoun

2. POS ELEMENT WRAPPING:
    For each word or phrase, wrap it in a <pos> element with the class being the short name
    of the noun-case or part-of-speech.
    Example: <pos class="nom">der Chef</pos>

3. NOUN-CASE GROUPING:
    Group noun-cases simply. Use only the basic case (e.g., 'nominative' instead of
    'article-nominative', 'proper-noun-nominative', or 'noun-nominative').

4. TOKEN COMBINATION:
    Combine consecutive tokens with the same POS class into a single <pos> element.
    Correct:  <pos class="nom">Der Glanz</pos>
    Incorrect: <pos class="nom">Der</pos> <pos class="nom">Glanz</pos>

5. PUNCTUATION NORMALIZATION:
    Transform non-ASCII German punctuation to ASCII equivalents:
    - „ (German opening quote) → "
    - " (German closing quote) → "
    - ‚ (German single opening quote) → '
    - ' (German single closing quote) → '
    - – (en-dash) → -
    - — (em-dash) → -

6. PRESERVE GERMAN CHARACTERS:
    Keep ö, ü, ä, ß and their capitalized versions (Ö, Ü, Ä, ẞ) as-is.
"""

import re
import argparse
import spacy

# Load German language model
nlp = spacy.load("de_core_news_sm")

# Mapping from spaCy tags to short forms
POS_MAPPING = {
    # These will just be overriden by noun-case detection
    "NOUN": "noun",
    "PROPN": "prop",
    "DET": "det",
    # Will be formatted as verbs
    "VERB": "verb",
    "AUX": "aux",
    # Standard POS tags
    "ADP": "adp",
    "ADV": "adv",
    "ADJ": "adj",
    "CCONJ": "cconj",
    "SCONJ": "sconj",
    "PRON": "pron",
}


# More specific case detection based on morphological tags
def get_case(token):
    """Extract grammatical case from token if available."""
    if token.morph.get("Case"):
        case = token.morph.get("Case")[0]
        case_map = {
            "Nom": "nom",
            "Acc": "acc",
            "Dat": "dat",
            "Gen": "gen",
        }
        return case_map.get(case)
    return None


def get_pos_class(token):
    """Get the appropriate POS class for a token."""
    pos = token.pos_

    # Priority: specific case information, then POS mapping
    if pos in ["NOUN", "PROPN", "DET"]:
        case = get_case(token)
        if case:
            return case
        return POS_MAPPING.get(pos, None)

    return POS_MAPPING.get(pos, None)


def normalize_punctuation(text):
    """Convert German quotation marks and dashes to ASCII equivalents."""
    replacements = {
        "„": '"',  # German opening quote to "
        "“": '"',  # German closing quote to "
        "‚": "'",  # German single opening quote to '
        "'": "'",  # German single closing quote to '
        "–": "-",  # en-dash to hyphen
        "—": "-",  # em-dash to hyphen
    }
    for german, ascii_char in replacements.items():
        text = text.replace(german, ascii_char)
    return text


def tag_german_text(text):
    """Tag German text with POS markers and return HTML output."""
    # Normalize punctuation
    text = normalize_punctuation(text)

    # Process with spaCy
    doc = nlp(text)

    result = []
    current_pos = None
    current_tokens = []

    for token in doc:
        pos_class = get_pos_class(token)

        # If punctuation or whitespace, add it directly
        if not token.is_punct and not token.is_space:
            if pos_class == current_pos:
                # Same POS, accumulate tokens
                current_tokens.append(token.text)
            else:
                # Different POS, flush current group and start new one
                if current_tokens and current_pos:
                    combined_text = " ".join(current_tokens)
                    result.append(f'<pos class="{current_pos}">{combined_text}</pos>')

                current_pos = pos_class
                current_tokens = [token.text] if pos_class else []
        else:
            # Flush current group before adding punctuation/space
            if current_tokens and current_pos:
                combined_text = " ".join(current_tokens)
                result.append(f'<pos class="{current_pos}">{combined_text}</pos>')
                current_pos = None
                current_tokens = []

            # Add punctuation or space
            if token.is_punct:
                result.append(token.text)
            else:
                result.append(" ")

    # Flush any remaining tokens
    if current_tokens and current_pos:
        combined_text = " ".join(current_tokens)
        result.append(f'<pos class="{current_pos}">{combined_text}</pos>')

    # Clean up output: remove extra spaces
    result = "".join(result)
    result = re.sub(r"\s+", " ", result)
    result = re.sub(r" (?=[,.!?;\"])", "", result)
    result = result.strip()

    return result


def parse_args(args=None):
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Tag German text with POS markers.")
    parser.add_argument(
        "text", nargs=argparse.REMAINDER, help="The German text to be tagged."
    )
    parsed_args = parser.parse_args(args)
    text = " ".join(parsed_args.text)
    return text


def main(args=None):
    """Main function to run the POS tagging."""
    text = parse_args(args)

    result = tag_german_text(text)
    return result


if __name__ == "__main__":
    output = main()
    print(output)
