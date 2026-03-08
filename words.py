# file named WORDS.txt
# DONE: open it
# DONE: read it
# DONE: split it into lines
# DONE: export tuple/list/set WORDS

WORDS = []

with open('WORDS.txt', 'r') as file:
	WORDS = [word.strip() for word in file.readlines()]

# print(WORDS[0])  # Print the first word to verify
