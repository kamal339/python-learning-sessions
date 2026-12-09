"""
Python Assignment

Write your solutions under the TODO placeholder for each question.
"""

# 1. Check if two strings have the same identity without using == or id().
# TODO: Write your solution here.
x="Hello"
y="Hello"
print(x is y)  # Output: True

# 2. Interpolate a variable into a string using:
#    a. An f-string
#    b. str.format()
# TODO: Write your solution here.
x="Hello"
# a. Using f-string
print(f"{x} World")  # Output: Hello World
# b. Using str.format()
print("{} World".format(x))  # Output: Hello World

# 3. Given a string, return the characters with the highest and lowest ASCII
#    values without using ord().
# TODO: Write your solution here.
heighest_char = max("Hello World")
lowest_char = min("Hello World")
print(f"Highest ASCII character: {heighest_char}, Lowest ASCII character: {lowest_char}")  # Output: Highest ASCII character: r, Lowest ASCII character:

# 4. Create a translation mapping from "aeiou" to "áéíóú" and use string
#    methods to translate this sentence:
#    "a speech sound produced by human beings when the breath flows out
#    through the mouth without being blocked by the teeth, tongue, or lips"
#
#    Expected output:
#    "á spééch sóúnd pródúcéd by húmán béíngs whén thé bréáth flóws óút
#    thróúgh thé móúth withóút béíng blóckéd by thé tééth, tóngúé, ór líps"
# TODO: Write your solution here.

# 5. Encode a string in "utf-16" format.
# TODO: Write your solution here.

# 6. Iterate over two lists at the same time and print corresponding values:
#    l1 = ['a', 'e', 'i', 'o', 'u']
#    l2 = ['á', 'é', 'í', 'ó', 'ú']
#
#    Expected format:
#    a --> á
#    e --> é
#    i --> í
#    o --> ó
#    u --> ú
# TODO: Write your solution here.

# 7. Use nested comprehensions to find the numbers in the range 300-500 that
#    are divisible by a single digit (2-9), excluding 1.
# TODO: Write your solution here.

# 8. Tokenize the paragraph below into a list of words, excluding the stop
#    words, using list comprehensions.
#
#    Paragraph:
#    Guido van Rossum, best known as the Python programming language author,
#    was born 31 January 1956 in Netherlands. In Python community, Van Rossum
#    is known as a BDFL (Benevolent Dictator for Life), which means that he
#    continues to oversee Python development process, and always making
#    decisions where necessary. He worked at Google from 2005 till 7 2012,
#    where he spent half of his time developing Python programming language.
#    In 2013, Guido started working for Dropbox Guido van Rossum was born and
#    grew up in Netherlands, where he received the Master's degree in the
#    mathematics and computer science from University of Amsterdam in 1982.
#    Guido later worked for various research institutes, such as Dutch Centrum
#    Wiskunde & Informatica (CWI), United States National Institute of
#    Standards and Technology (NIST), and also Corporation for National
#    Research Initiatives (CNRI).
#
#    Stop words: {"a", "the", "is", "are", "an", "as", "at", "be"}
# TODO: Write your solution here.

# 9. Create a module named calc.py with the following functions:
#    a. A function to find the factorial of a number.
#    b. A function that returns the log10 of a given number.
#    c. A function to convert a value in degrees to radians.
#    Then use the functions by importing them in another module named maths.py.
#    Use "from <module> import <function>" to import only functions a and d
#    from calc.py. The source question refers to function d, though only a-c
#    are listed above.
# TODO: Write your solution here.

# 10. Write a program to handle the following exceptions:
#     a. KeyboardInterrupt
#     b. NameError
#     c. ArithmeticError
#     Use try, except, else, and finally blocks.
# TODO: Write your solution here.

# 11. Translate each statement into a regular expression:
#     a. A digit at the beginning of the string and a digit at the end.
#     b. A string containing only whitespace characters or word characters.
#     c. A string containing no whitespace characters.
# TODO: Write your solution here.

# 12. Write a program using the re module that loops through the lines of a
#     file or standard input (each line contains a single word) and prints all
#     words containing two adjacent vowels.
# TODO: Write your solution here.

# 13. Implement a Person class with:
#     a. A class attribute to hold the number of Person instances.
#     b. An initializer that sets first name and last name.
#     c. A class method that returns the number of Person instances.
#     Create a few instances and use the class method to print the count.
# TODO: Write your solution here.

# 14. Define a class with a static method get_current_day() that returns the
#     details in the locale's appropriate data representation format. Use
#     __str__ and __repr__ to represent the current day in these formats:
#     a. The <day> of the <month> in the year <2022>
#     b. A developer-friendly string representation of the object.
# TODO: Write your solution here.

# 15. Define a Product class. Each product instance should have an id, name,
#     and price. Use a generator object to allocate product IDs.
#     Implement a Depot class. Each depot instance has an inventory of
#     products, with instance methods to add, remove, display, find products
#     by name, and sort products by price.
#     Product names must not be duplicated.
# TODO: Write your solution here.

# 16. Create a ListOfStrings class. Extend the list class append() method so
#     that only string objects can be added. Raise TypeError with an
#     appropriate error message if another type is added. Ensure all strings
#     added to the list are in title case. (Hint: Use super().)
# TODO: Write your solution here.
