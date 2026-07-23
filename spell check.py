from spellchecker import SpellChecker

# Create spell checker object
spell = SpellChecker()

def autocorrect_text(text: str):
    """
    Takes a sentence, returns:
      - corrected sentence
      - list of (original_word, corrected_word)
    """
    words = text.split()  # simple split by spaces
    corrected_words = []
    changes = []  # to store (wrong, corrected)

    for w in words:
        # Ignore numbers and very short tokens
        if w.isdigit() or len(w) <= 1:
            corrected_words.append(w)
            continue

        # Remove common punctuation attached to word
        prefix = ""
        suffix = ""
        core = w

        # Handle punctuation at start
        while len(core) > 0 and not core[0].isalnum():
            prefix += core[0]
            core = core[1:]

        # Handle punctuation at end
        while len(core) > 0 and not core[-1].isalnum():
            suffix = core[-1] + suffix
            core = core[:-1]

        if core == "":
            corrected_words.append(w)
            continue

        # Find best correction
        corrected_core = spell.correction(core)

        # Save change if different
        if corrected_core != core:
            changes.append((core, corrected_core))

        corrected_word = prefix + corrected_core + suffix
        corrected_words.append(corrected_word)

    corrected_text = " ".join(corrected_words)
    return corrected_text, changes


if __name__ == "__main__":
    user_text = input("Enter text to spell-check: ")

    corrected, changes = autocorrect_text(user_text)

    print("\n--- Original ---")
    print(user_text)
    print("\n--- Corrected ---")
    print(corrected)

    print("\n--- Changes ---")
    if not changes:
        print("No spelling mistakes found ✅")
    else:
        for wrong, right in changes:
            print(f"{wrong}  →  {right}")
