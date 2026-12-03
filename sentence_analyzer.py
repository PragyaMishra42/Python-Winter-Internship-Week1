"""
Sentence Analysis Tool - Week 3 Python Internship Assignment.
Provides a reusable function that computes total word count, longest word,
and case-insensitive word frequency using a Python dictionary.
"""

import string


def analyze_sentence(sentence: str) -> tuple[int, str, dict[str, int]]:
    """
    Analyze a sentence and return (total_words, longest_word, word_frequencies).
    Word matching is case-insensitive and strips basic leading/trailing punctuation.
    """
    if not sentence or not sentence.strip():
        return 0, "", {}

    cleaned_words = [
        token.strip(string.punctuation) for token in sentence.lower().split()
    ]
    words = [word for word in cleaned_words if word]

    if not words:
        return 0, "", {}

    word_freq: dict[str, int] = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1

    longest_word = max(words, key=len)
    return len(words), longest_word, word_freq


def display_analysis(sentence: str) -> None:
    """Run analyze_sentence and print formatted results."""
    print(f'Input Sentence : "{sentence}"')
    total_words, longest_word, word_freq = analyze_sentence(sentence)

    if total_words == 0:
        print("Result         : Empty sentence (no valid words found).\n")
        return

    print(f"Total Words    : {total_words}")
    print(f"Longest Word   : '{longest_word}' ({len(longest_word)} characters)")
    print("Word Frequency :")
    for word, count in word_freq.items():
        print(f"  - {word:<15}: {count}")
    print()


def main() -> None:
    """Test analyze_sentence across multiple example sentences."""
    print("=== Sentence Analysis Results ===\n")
    sample_sentences = [
        "Python functions and Python dictionaries make code clean, modular, and reusable!",
        "Data structures, loops, and functions: learn Python step-by-step.",
        "   ",
    ]
    for sample in sample_sentences:
        display_analysis(sample)


if __name__ == "__main__":
    main()
