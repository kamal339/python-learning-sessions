# Python Learning Sessions

Based on your slide and AI discussion, here is a polished version:

## Why Python for AI?

### Simple Syntax

- Easy to read, write, and understand.
- Faster learning curve for beginners and professionals.

### Huge Library Ecosystem

- NumPy for numerical computing
- Pandas for data analysis
- Matplotlib & Seaborn for visualization
- Scikit-learn for machine learning
- TensorFlow & PyTorch for deep learning
- Flask & FastAPI for AI-powered web applications

### Strong Community Support

- Large global developer community.
- Extensive documentation, tutorials, and forums.

### Open Source

- Free to use, modify, and distribute.
- No licensing cost.

### Interpreted Language

- No compilation required.
- Faster development and experimentation.

### Interactive Development

- Works well with Jupyter Notebooks and interactive shells.
- Ideal for data exploration and model testing.

### Easy to Learn and Program

- Clean, readable code.
- Less code compared to Java, C++, or C# for the same task.

### Thousands of Third-Party Modules

- Rich ecosystem of AI, data science, automation, and cloud libraries.

### Rapid Prototyping

- Quickly build and test AI models.
- Accelerates research and innovation.

### Industry Standard for AI

- Used by OpenAI, Google, Microsoft, Amazon, Netflix, and many other companies.

## One-Line Summary

Python is the preferred language for AI because it combines simplicity, powerful libraries, open-source flexibility, and a vast ecosystem that accelerates machine learning and AI development.

## Day 1: Python Basics

### Basic Program Structure

- Import modules with `import`, define reusable logic in functions, and call a `main()` function to organize a script.
- Use `if __name__ == "__main__":` to run the entry point only when the file is executed directly, not when it is imported.
- Python uses indentation to group statements in functions and control-flow blocks.

### Variables and Types

- Assign values with `=`. Python infers a variable's type from its current value; check it with `type()`.
- Variable names are case-sensitive, cannot contain spaces, and should be descriptive. They can start with a letter or underscore.
- Multiple variables can be assigned in one statement, such as `a, b = 10, 20`, or assigned the same value, such as `x = y = 100`.
- A variable can be assigned a value of a different type later; Python is dynamically typed.

### Input and Output

- `input()` displays a prompt and always returns the entered value as a string.
- Convert input before doing numeric calculations, for example `age = int(input("Enter your age: "))`.
- Use `print()` to display values. It can print multiple values separated by spaces.

### F-Strings

- Prefix a string with `f` to insert expressions or variable values inside braces: `f"Hello, {name}!"`.
- F-strings are a readable alternative to combining strings and variables with commas or concatenation.

### Type Conversion

- Explicitly convert values with functions such as `int()`, `float()`, and `str()`. For example, `int("25")` produces the integer `25`.
- Conversion only works when the value can be represented by the requested type; invalid text raises a `ValueError`.
- Python also performs some implicit conversions in expressions, such as converting an integer to a float when adding it to a float.

## Python Data Structures

Data structures store and organize multiple values in a single variable. Python's built-in structures include lists, tuples, sets, and dictionaries.

| Data structure | Syntax | Ordered | Mutable | Duplicate values |
|---|---|---|---|---|
| List | `[1, 2, 3]` | Yes | Yes | Allowed |
| Tuple | `(1, 2, 3)` | Yes | No | Allowed |
| Set | `{1, 2, 3}` | No | Yes | Removed |
| Dictionary | `{"name": "Alice", "age": 30}` | Yes | Yes | Keys cannot be duplicated |

### Lists

A list is an ordered, mutable collection enclosed in square brackets. It can grow or shrink and can contain duplicate values or values of different types.

```python
shopping_list = ["milk", "bread", "eggs"]
shopping_list.append("fruit")
shopping_list[0] = "coffee"

print(shopping_list)
```

Common operations include `append()` to add an item, `remove()` or `pop()` to remove an item, and indexing with `shopping_list[0]` to access the first item.

### Tuples

A tuple is an ordered, immutable collection enclosed in parentheses. Use a tuple when the values should remain fixed, such as coordinates.

```python
point = (10, 20)
print(point[0])  # 10
```

Tuple values cannot be changed or reordered after creation.

### Sets

A set is a mutable, unordered collection enclosed in curly braces. It automatically removes duplicate values and is useful for unique items.

```python
unique_numbers = {1, 2, 2, 3}
unique_numbers.add(4)

print(unique_numbers)
```

Sets do not guarantee an element's output order, and they are useful for operations such as finding unique words or common values.

### Dictionaries

A dictionary stores ordered key-value pairs in curly braces. Keys must be unique, while values may be duplicated.

```python
student = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

student["age"] = 31
print(student["name"])  # Alice
```

Use a dictionary to store records and look up values by key.

### Choosing a Data Structure

- Use a **list** for an ordered collection that must change.
- Use a **tuple** for a fixed collection of ordered values.
- Use a **set** for unique values when order does not matter.
- Use a **dictionary** to associate keys with values.

See [7_data_structures.py](/Day1/7_data_structures.py) for a runnable example of these data structures.
