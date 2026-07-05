def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def count_sentences(text):
    endings = '.!?'
    return sum(1 for char in text if char in endings)
