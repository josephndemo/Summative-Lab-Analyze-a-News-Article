News Article Text Analysis (Python)
Overview

This project is a simple Python program that performs basic text analysis on a news article.
It analyzes the text to extract useful insights such as word frequency, sentence count, and paragraph structure.

The program is designed using modular Python files to keep the code organized and easy to maintain.

Features

The program performs the following text analysis tasks:

Count Specific Word – Counts how many times a chosen word appears in the article.

Identify Most Common Word – Finds the word that appears most frequently.

Calculate Average Word Length – Computes the average length of words in the text.

Count Paragraphs – Counts paragraphs based on blank lines.

Count Sentences – Counts sentences based on punctuation (., !, ?).

Project Structure
pythonAssessment/
│
├── pythonAssessment.py      # Main program that runs the analysis
├── word_analysis.py         # Functions for word-based analysis
├── structure_analysis.py    # Functions for paragraph and sentence counting
└── utils.py                 # Helper functions
Requirements

Python 3.x

No external libraries are required (only built-in Python modules).

How to Run the Program

Open a terminal.

Navigate to the project folder:

cd pythonAssessment

Run the program:

python3 pythonAssessment.py

Enter the news article text and the word you want to search for when prompted.

Example Output
=== News Article Text Analysis ===
Enter the news article text:
Enter the word to count: economy

=== Analysis Results ===
The word 'economy' appears 3 time(s).
Most common word: the
Average word length: 4.52
Number of paragraphs: 2
Number of sentences: 5