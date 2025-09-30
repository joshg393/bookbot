

def get_book_text(path):
	with open(path) as f:
		return f.read()

def main():
	path = "books/frankenstein.txt"
	words = get_book_text(path).split()
	num_words = len(words)
	print(f"Found {num_words} total words")

main()

	


