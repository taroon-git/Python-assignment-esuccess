# Part 1: Coding Challenges


# Q1. String & List Manipulation

# Write a function that takes a sentence and returns:
# •Total word count
# •Longest word (if multiple words have the same max length, return the first one
# encountered)
# •
# A list of unique words sorted alphabetically


# Example:
# Input: "python is great and python is fun."
# Output: (6, "python", ["and", "fun", "great", "is", "python"])



def analyze_sentence(sentence):
    clean_sentence = ''.join(char if char.isalnum() or char.isspace() else ' ' for char in sentence)

    ## split into words
    words = clean_sentence.split()
    total_words = len(words)
    longest_word = max(words, key=len)
    unique_sorted_words = sorted(set(words))

    return total_words, longest_word, unique_sorted_words
## Usecase

sentence = "python is great and python is fun."
print(analyze_sentence(sentence))



# def analyze_sentence(sentence):

#     sentence = sentence.lower()

#     punc = r''',.;?!:"'''
#     for p in punc:
#         sentence = sentence.replace(p, ' ')

#     words = list(filter(None, sentence.split()))

#     total_word_count = len(words)

#     if not words:
#         longest_word = ""
#     else:
#         longest_word = max(words, key=len)

#     unique_words_sorted = sorted(list(set(words)))

#     return (total_word_count, longest_word, unique_words_sorted)


# inputstr = "python is great and python is fun."
# print(analyze_sentence(inputstr))