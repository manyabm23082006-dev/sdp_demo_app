def is_palindrome(text: str) -> bool:
	"""Return whether text reads the same forward and backward.

	Comparison ignores letter case, spaces, and punctuation.
	"""
	normalized = "".join(char.lower() for char in text if char.isalnum())
	return normalized == normalized[::-1]


if __name__ == "__main__":
	value = input("Enter text: ")
	print("Palindrome" if is_palindrome(value) else "Not a palindrome")
