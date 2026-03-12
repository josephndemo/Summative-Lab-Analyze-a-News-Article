from word_analysis import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length
)

from structure_analysis import (
    count_paragraphs,
    count_sentences
)


def main():
    print("=== News Article Text Analysis ===")

    article = input("Enter the news article text:\n")
    search_word = input("Enter the word to count: ")

    word_count = count_specific_word(article, search_word)
    most_common = identify_most_common_word(article)
    avg_word_length = calculate_average_word_length(article)
    paragraph_count = count_paragraphs(article)
    sentence_count = count_sentences(article)

    print("\n=== Analysis Results ===")
    print(f"The word '{search_word}' appears {word_count} time(s).")
    print(f"Most common word: {most_common}")
    print(f"Average word length: {avg_word_length:.2f}")
    print(f"Number of paragraphs: {paragraph_count}")
    print(f"Number of sentences: {sentence_count}")


if __name__ == "__main__":
    main()