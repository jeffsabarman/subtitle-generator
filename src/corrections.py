import re

# Word replacements applied to every transcribed word before subtitles are built.
# Add new entries as "wrong": "right". Matching is case-insensitive in both lists,
# and punctuation is always kept (e.g. "flavor," -> "flavour,").

# Replacement copies the capitalisation of the original word
WORD_CORRECTIONS = {
    # US -> British spelling
    "flavor": "flavour",
    "flavors": "flavours",
    "favorite": "favourite",
    "favorites": "favourites",
    "savory": "savoury",
    "cozy": "cosy",
}

# Replacement is always written exactly as typed here,
# whatever the capitalisation of the original word ("Noodish" -> "noodle dish").
EXACT_CORRECTIONS = {
    # Transcription mistakes
    "noodish": "noodle dish",
}


_WORD_PATTERN = re.compile(r"^(\W*)(.*?)(\W*)$")

_CORRECTIONS = {
    wrong.lower(): right.lower()
    for wrong, right in WORD_CORRECTIONS.items()
}

_EXACT = {
    wrong.lower(): right
    for wrong, right in EXACT_CORRECTIONS.items()
}


def correct_word(text: str) -> str:
    prefix, core, suffix = _WORD_PATTERN.match(text.strip()).groups()
    key = core.lower()

    if key in _EXACT:
        return f"{prefix}{_EXACT[key]}{suffix}"

    replacement = _CORRECTIONS.get(key)
    if replacement is None:
        return text.strip()

    if core.isupper() and len(core) > 1:
        replacement = replacement.upper()
    elif core[:1].isupper():
        replacement = replacement[:1].upper() + replacement[1:]

    return f"{prefix}{replacement}{suffix}"
