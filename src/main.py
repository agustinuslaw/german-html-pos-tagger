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
    - „ (German opening quote) to "
    - " (German closing quote) to "
    - ‚ (German single opening quote) to '
    - ' (German single closing quote) to '
    - – (en-dash) to -
    - — (em-dash) to -

6. PRESERVE GERMAN CHARACTERS:
    Keep ö, ü, ä, ß and their capitalized versions (Ö, Ü, Ä, ẞ) as-is.
"""

import re
import argparse
import token
import spacy

LANG_ALIASES = {
    "de": "de_core_news_sm",
    "en": "en_core_web_sm",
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
    # Handle special cases
    if pos == "PRON":
        pron_type = token.morph.get("PronType")
        # relative, interrogative, demonstrative, indefinite, personal, total, article, emphatic, exclusive
        if "Rel" in pron_type:
            return "pron rel"
        elif "Int" in pron_type:
            return "pron int"
        elif "Dem" in pron_type:
            return "pron dem"
        elif "Ind" in pron_type:
            return "pron ind"
        elif "Prs" in pron_type:
            return "pron prs"
        elif "Tot" in pron_type:
            return "pron tot"
        elif "Art" in pron_type:
            return "pron art"
        elif "Emp" in pron_type:
            return "pron emp"
        elif "Exc" in pron_type:
            return "pron exc"
        else:
            return "pron"
    
    # Priority: specific case information, then POS mapping
    if pos in ["NOUN", "PROPN", "DET"]:
        case = get_case(token)
        if case:
            return case
        return pos.lower()

    return pos.lower()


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


def tag_text(nlp, text):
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

        if token.text == "nicht":
            print(f"Found 'nicht' token: {token.text}, POS: {token.pos_}, Morph: {token.morph}, Context: {token.head} ")
            print(f"{token.head.text_with_ws in current_tokens} ")
        
        # If punctuation or whitespace, add it directly
        if not token.is_punct and not token.is_space:
            
            if pos_class == current_pos:
                # Same POS, accumulate tokens
                current_tokens.append(token.text_with_ws)
            elif pos_class == "part" and token.head.text_with_ws in current_tokens:
                # Particle follows its head, accumulate tokens
                current_tokens.append(token.text_with_ws)
            elif current_pos == "part" and pos_class != "part":
                # No current POS, start new group with particle
                current_pos = pos_class
                current_tokens.append(token.text_with_ws)
            else:
                # Different POS, flush current group and start new one
                if current_tokens and current_pos:
                    combined_text = "".join(current_tokens)
                    result.append(f'<pos class="{current_pos}">{combined_text}</pos>')

                current_pos = pos_class
                current_tokens = [token.text_with_ws] if pos_class else []
        else:
            # Flush current group before adding punctuation/space
            if current_tokens and current_pos:
                combined_text = " ".join(current_tokens)
                result.append(f'<pos class="{current_pos}">{combined_text}</pos>')
                current_pos = None
                current_tokens = []

            # Add punctuation or space 
            if token.is_punct:
                result.append(token.text_with_ws)
            else:
                result.append(" ")

    # Flush any remaining tokens
    if current_tokens and current_pos:
        combined_text = "".join(current_tokens)
        result.append(f'<pos class="{current_pos}">{combined_text}</pos>')

    # Clean up output: remove extra spaces
    result = "".join(result)
    result = re.sub(r"\s+", " ", result)
    result = re.sub(r" (?=[,.!?;])", "", result)
    result = result.strip()

    return result


def parse_args(args=None):
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Tag German text with POS markers.")
    parser.add_argument(
        "-l", "--lang",
        type=str,
        default="de_core_news_sm",
        help="Language model to use (e.g., de_core_news_sm for German, en_core_web_sm for English).",
    )
    parser.add_argument(
        "text_args", nargs=argparse.REMAINDER, help="The German text to be tagged. Doesn't have to be quoted if passed as last argument(s)."
    )
    parsed_args = parser.parse_args(args)
    
    return parsed_args

def load_model(model_name):
    """ Load the specified spaCy model, or throw an error with instructions if not found."""
    model_name = LANG_ALIASES.get(model_name, model_name)
    try:
        return spacy.load(model_name)
    except Exception as e:
        print(f"Model '{model_name}' not found or failed to load: {e}")
        print(f"Please execute the following command to download the model in your venv:")
        print(f"python -m spacy download {model_name}")
        raise e

def main(args=None):
    """Main function to run the POS tagging."""
    parsed_args = parse_args(args)
    lang_model_name = parsed_args.lang.lower()
    text = " ".join(parsed_args.text_args)

    nlp = load_model(lang_model_name)

    result = tag_text(nlp, text) 
    print(result)


if __name__ == "__main__":
    main()
