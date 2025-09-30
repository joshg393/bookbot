def make_report(path):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {path}...")
	print("----------- Word Count ----------")
	print(get_num_words(path))
	print("--------- Character Count -------")
	characters = list(get_book_text(path).lower())
	dict_list = []
	uniques = []
	for character in characters:
		if character not in uniques and character.isalpha():
			uniques.append(character)
	for unique in uniques:
		value = characters.count(unique)
		dict_list.append({"name": unique, "number": value})
	def sort_on(items):
		return items["number"]
	dict_list.sort(reverse=True, key=sort_on)
	for i in range(len(dict_list)):
		print(f"{dict_list[i]["name"]}: {dict_list[i]["number"]}")
	return "============= END ==============="

def get_book_text(path):
	with open(path) as f:
		return f.read()

def get_num_words(path):
	words = get_book_text(path).split()
	num_words = len(words)
	return f"Found {num_words} total words"

def get_num_characters(path):
	characters = list(get_book_text(path).lower())
	dictionary = {}
	uniques = []
	for character in characters:
		if character not in uniques:
			uniques.append(character)
	for unique in uniques:
		value = characters.count(unique)
		dictionary[unique] = value
	return dictionary
	


