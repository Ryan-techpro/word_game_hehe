from words import WORDS
from rich.console import Console
import random

console = Console(width=40)

playing = True

WORD = "snake"
EXPECTED_LENGTH = 5

guesses = []

def refresh_page(headline):
	console.clear()
	console.rule(f"[bold blue]:fire::boom::fire: {headline}:tm: :boom::fire::boom:[/]\n")

def show_guesses (word: str):
	for guess in guesses:
		styled_guess = []

		for letter, correct in zip(guess, word):
			if letter == correct:
				style = "bold white on #6ca965"
			elif letter in word:
				style = "bold white on #c8b653"
			else:
				style = "bold white on #787c7f"
			styled_guess.append(f"[{style}]{letter.upper()}[/]")
		console.print("".join(styled_guess), justify="center")

def game(word):
	refresh_page("ryandle")

	for guess_num in range(1, 7):
		guess = input(f"Guess #{guess_num}: ").lower().strip()

		while len(guess) != EXPECTED_LENGTH or not guess in WORDS or not guess.isalpha():
			if len(guess) != EXPECTED_LENGTH:
				print(f"Your guess must be {EXPECTED_LENGTH} letters long.")
			elif not guess.isalpha():
				print("Your guess must only contain letters.")
			elif guess not in WORDS:
				print("Not a valid word.")
			guess = input(f"Guess #{guess_num}: ").lower().strip()
		
		guesses.append(guess)
		refresh_page("ryandle")
		show_guesses(word)

		# FIXME: Repeated yellow letters
		# TODO: Random words

		if guess == word:
			console.print(f"yay U nailed it! You guessed the word in {guess_num} tries!", style="bold green", justify="center")
			break


def compare_words(guess, word):
	# word:  SNAKE
	# guess: CRANE

	# (C, S) "C" == "S" -> False
	# (R, N) "R" == "N" -> False
	# (A, A) "A" == "A" -> True -> "A"
	# (N, K) "N" == "K" -> False
	# (E, E) "E" == "E" -> True -> "E"

	correct_letters = {
		letter for letter, correct in zip(guess, word) if letter == correct
	}  # -> {'A', 'E'}

	# {"S", "N", "A", "K", "E"}
	# {"C", "R", "A", "N", "E"}
	# -> misplaced_letters = {"A", "N", "E"} - correct_letters -> {"N"}

	misplaced_letters = set(guess) & set(word) - correct_letters

	# {"C", "R", "A", "N", "E"} - {"S", "N", "A", "K", "E"} -> {"C", "R"}

	wrong_letters = set(guess) - set(word)

	return correct_letters, misplaced_letters, wrong_letters


# Word and Guess
# - What letters are correctly placed
# - what letters are in the wrong place
# - what letters are not in the word at all

if __name__ == "__main__":
	while playing:
		# clear guesses
		guesses.clear()
		# play game
		game(
			random.choice(WORDS)
		)
		# game win/lose
		# play again? (loop if yes)
		playing = input("Game over! Play again? ").lower().strip() in ("yes", "yea", "sure","yeah","yessir","oh yea","oh yeah","bet","u becha","ok","okay","y","of course","yah","yep","yup","okey dokey","okey-dokey","okey doke","okey-doke","oky doky","oky-doky")

	console.print("Thanks for playing!", style="bold blue", justify="center")
