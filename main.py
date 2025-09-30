import sys
from stats import make_report
from stats import get_num_words
from stats import get_book_text
from stats import get_num_characters


def main():
	if len(sys.argv) == 2:
		path = sys.argv[1]
		print(make_report(path))
	else:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
main()

