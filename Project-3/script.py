import string

def ispangram(str1, alphabet=string.ascii_lowercase):
    """
    Check if a given string is a pangram.

    A pangram is a sentence containing every letter of the alphabet at least once.

    Args:
        str1 (str): the input string.
        alphabet (str): The alphabet to check against.

    Returns:
        bool: True if the string is a pangram, False otherwise.
    """
    str1 = str1.lower().replace(" ","")
    return set(alphabet).issubset(set(str1))

print("Check if the phrase is a panagram")
phrase = input("Please enter a phrase: ")
print(ispangram(phrase))