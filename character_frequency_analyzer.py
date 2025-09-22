from pprint import pprint # First we import the pprint module to display the data in a more readable format

# This is the sentence we are going to analyze to find the most repeated character in the sentence
sentence = "Pick the most repeated character in this sentence."


char_frequency = {} # We create an empty dictionary. Here we are going to put the number of repetitions per character.


for char in sentence:               # We iterate through each character in the sentence
    if char in char_frequency:      
        char_frequency[char] += 1   # If the character is already in the dictionary, we increment its count by 1
    else:
        char_frequency[char] = 1    # If it's not in the dictionary, we add it with an initial count of 1
pprint(char_frequency, width=1)     # We use pprint to sort the result and to see it better.

# We sort the dictionary items by frequency in descendding order (most frequent first)
char_frequency_sorted = sorted(char_frequency.items(),
                               key=lambda kv:kv[1],
                               reverse=True)

# Here we have two print statements. 
pprint(char_frequency_sorted)       # First, we display all characters sorted by frequency (descending).
print(char_frequency_sorted[0])     # Second, we extract and print only the most frequent character.
