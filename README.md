# 🐍 Python Learning Journey — From Scratch

> A practical record of learning Python from the fundamentals to object-oriented programming and advanced Python concepts, with the long-term goal of building a strong foundation for Artificial Intelligence and Machine Learning.

This repository documents my hands-on Python learning process. It contains small experiments, concept demonstrations, practice problems, notes, and mini-programs written while learning. The focus is on understanding how Python works by writing and testing code rather than only collecting theory.

**Learning direction:** Python fundamentals → problem solving → data structures → functions → OOP → advanced Python → NumPy/Pandas → Machine Learning → Deep Learning → AI engineering.

---

## 📌 Repository at a glance

- **Language:** Python
- **Editor:** Visual Studio Code
- **Current scope:** Python fundamentals, strings, control flow, collections, functions, OOP and selected advanced concepts
- **Style:** Topic-wise folders containing focused examples and practice programs
- **Status:** Actively maintained learning repository

---

## 📚 What I have learned and implemented

The checkmarks below indicate topics represented by code, examples, notes or exercises in the repository. They do not imply mastery of every edge case or production-level use.

### 1. Python fundamentals

Folder: `python fundamentals/`

- [x] Writing and running a first Python program (`Hello, World!`).
- [x] Using `print()` to display output.
- [x] Printing multiple values and formatting output.
- [x] Using the `sep` and `end` arguments of `print()`.
- [x] Variables and assigning values.
- [x] Variable naming and identifiers.
- [x] Understanding operands and expressions.
- [x] Numeric data types: `int`, `float` and `complex`.
- [x] Boolean values: `True` and `False`.
- [x] Strings.
- [x] Sequence types: lists and tuples.
- [x] Mapping type: dictionaries.
- [x] The `None` value.
- [x] Inspecting values with `type()`.
- [x] Taking user input with `input()`.
- [x] Converting input values using type casting.
- [x] Integer, floating-point, string and Boolean conversions.
- [x] Understanding why incompatible data types cannot always be combined directly.
- [x] Comments and escape sequences.
- [x] Multi-line strings and basic output formatting.
- [x] Understanding the return value of `print()` and the `NoneType`.
- [x] Checking function return types with `type()`.
- [x] Character encoding basics with `ord()` and `chr()`.

**Practice programs present:** addition of numbers, age calculator, average of three numbers, Boolean conversion examples, shopping bill, temperature converter, and basic variable/type demonstrations.

### 2. Strings

Folder: `strings/`

**String fundamentals**
- [x] Creating and storing strings.
- [x] String indexing.
- [x] Positive and negative indexing.
- [x] String slicing.
- [x] Extracting the last `n` characters.
- [x] Reversing a string.
- [x] Understanding that strings are immutable.

**String methods and operations**
- [x] `len()` — finding string length.
- [x] `count()` — counting occurrences.
- [x] `find()` — finding a substring and understanding the `-1` result when it is absent.
- [x] `replace()` — replacing substrings, including limiting replacements with `count`.
- [x] `split()` — splitting a string into a list.
- [x] `join()` — joining iterable elements into a string.
- [x] `strip()` — removing surrounding whitespace.
- [x] `upper()` and `lower()`.
- [x] `capitalize()` and title-style text conversion examples.
- [x] Checking string content with methods such as `isalnum()`.
- [x] Combining string methods in a sequence.
- [x] Comparing manual character counting with the built-in `count()` method.

**String practice problems present**
- [x] Concatenating strings.
- [x] Accessing the first character.
- [x] Slicing strings.
- [x] Replacing parts of a string.
- [x] Checking alphanumeric content.
- [x] Removing vowels.
- [x] Checking palindromes.
- [x] Practising common string methods.

### 3. Control flow and loops

Folder: `control-flow/`

**Conditional statements**
- [x] `if` statements.
- [x] `if-else` decision making.
- [x] Multiple conditions and `elif`-style logic.
- [x] Nested/combined decision logic through examples.
- [x] Comparison and logical conditions in practical programs.
- [x] Grade evaluation.
- [x] Number classification.
- [x] Discount calculation.

**`match-case`**
- [x] `match` and `case` syntax.
- [x] Using `case _` as the default/fallback case.
- [x] Building a simple menu/choice-based flow.
- [x] A day-of-the-week example.
- [x] A lottery-style choice example.

**`for` loops**
- [x] Iterating with `for`.
- [x] Using `range()`.
- [x] Repeating a task for a known number of iterations.
- [x] Generating multiplication tables.
- [x] Printing patterns.
- [x] Calculating the sum of digits.
- [x] Using `pass` as a placeholder statement.

**`while` loops**
- [x] Repeating execution with `while`.
- [x] Building condition-controlled loops.
- [x] Password-checking logic.
- [x] Palindrome-related practice.
- [x] Using input to control loop termination.

### 4. Python data structures

Folder: `data_structures/`

**Lists**
- [x] Creating lists.
- [x] Storing mixed data types.
- [x] Ordered and mutable behaviour.
- [x] Allowing duplicate elements.
- [x] Accessing and modifying list elements.
- [x] `append()`.
- [x] `remove()`.
- [x] `insert()`.
- [x] `extend()`.
- [x] `count()`.
- [x] `index()`.
- [x] `reverse()`.
- [x] `sort()`, including sorting mixed values with a key such as `str`.
- [x] `len()` and the `__len__()` special method.
- [x] List comprehensions.
- [x] Understanding that list methods which mutate a list generally modify it in place and often return `None`.

**Tuples**
- [x] Creating tuples.
- [x] Ordered and immutable behaviour.
- [x] Allowing duplicate values and mixed data types.
- [x] Understanding the single-element tuple comma: `(value,)`.
- [x] Tuple unpacking.
- [x] Common tuple operations and methods.

**Sets**
- [x] Creating sets.
- [x] Understanding uniqueness of elements.
- [x] Basic set operations and methods.
- [x] Set-related practice problems.

**Dictionaries**
- [x] Creating key-value mappings.
- [x] Accessing and working with dictionary values.
- [x] Basic dictionary operations.
- [x] Common dictionary methods.
- [x] Dictionary comprehensions.
- [x] Dictionary-focused practice problems.

**Problem solving**
- [x] List exercises (`list01.py` to `list05.py`).
- [x] Dictionary exercises (`dict01.py` to `dict04.py`).
- [x] Set exercises (`set01.py` and `set02.py`).

### 5. Functions

Folder: `functions/`

- [x] Defining functions with `def`.
- [x] Calling functions.
- [x] Function names and parameters.
- [x] Passing arguments to functions.
- [x] Returning values with `return`.
- [x] Understanding the difference between printing and returning a value.
- [x] Reusing code through functions.
- [x] Writing docstrings.
- [x] Local and global variable concepts are introduced in the practice material.
- [x] Default arguments.
- [x] Positional arguments.
- [x] Keyword arguments.
- [x] Lambda functions.
- [x] Using lambda expressions for sum, product, square and cube operations.
- [x] Passing/importing code from another Python file.
- [x] Recursion through a Fibonacci example.
- [x] A sum-of-digits function problem.
- [x] Using `map()` in an example.
- [x] Using `filter()` in an example.
- [x] Using `reduce()` in an example.

### 6. Object-Oriented Programming (OOP)

Folder: `object oriented programming/`

**Core OOP**
- [x] Understanding the purpose of object-oriented programming.
- [x] Classes as templates/blueprints.
- [x] Objects as instances of classes.
- [x] Creating objects.
- [x] Instance attributes and methods.
- [x] The `self` parameter.
- [x] Constructors using `__init__()`.
- [x] Class attributes.
- [x] Accessing attributes and methods through objects.
- [x] Object introspection examples.

**OOP principles and relationships**
- [x] Inheritance.
- [x] Parent/base classes and child/derived classes.
- [x] Method overriding.
- [x] Polymorphism through common method names with different implementations.
- [x] Using `super()` to access parent-class behaviour and constructors.

**Further OOP concepts**
- [x] Operator overloading.
- [x] Special/dunder methods.
- [x] Implementing arithmetic behaviour using methods such as `__add__`, `__sub__`, `__mul__` and `__truediv__`.
- [x] Introduction to getters and setters.
- [x] The `@property` decorator.
- [x] Property setters using `@property_name.setter`.
- [x] Static methods.
- [x] Class methods.
- [x] Instance methods.

**OOP practice**
- [x] Employee-management exercise.
- [x] Additional small OOP problems.
- [x] Point objects and arithmetic operator overloading.
- [x] Student-name properties with getter/setter examples.

### 7. Advanced Python concepts

Folder: `advanced python concepts/`

**Variable-length arguments**
- [x] `*args` for variable positional arguments.
- [x] Understanding that `args` collects positional arguments into a tuple.
- [x] `**kwargs` for variable keyword arguments.
- [x] Combining arguments and forwarding them to functions.
- [x] Using `functools.reduce()` with a variable number of arguments.

**Decorators**
- [x] Understanding that functions are first-class objects.
- [x] Passing a function as an argument.
- [x] Returning a function from another function.
- [x] Nested functions and wrapper functions.
- [x] The `@decorator` syntax.
- [x] Decorators that accept arguments.
- [x] A repeat decorator that executes a function multiple times.
- [x] A timer decorator example.
- [x] Notes on reusable logging, timing, validation and exception-handling use cases.

**Exception handling**
- [x] `try` and `except`.
- [x] Handling invalid input.
- [x] Catching exceptions and inspecting exception messages.
- [x] `else` and `finally` examples.
- [x] Raising custom errors with `raise`.
- [x] Exploring common error types.

**Getters and setters**
- [x] Retrieving property values.
- [x] Updating property values.
- [x] Using `@property` and setter decorators to control attribute access.

**Higher-order functions**
- [x] `map()`.
- [x] `filter()`.
- [x] `reduce()`.

**Other advanced language features**
- [x] Magic methods / dunder methods.
- [x] Static methods and class methods.
- [x] The assignment expression / walrus operator `:=`.
- [x] Using the walrus operator in a `while` loop.

---

## 🧪 Practice programs and mini-exercises

The repository contains small programs that apply concepts in context, including:

- Hello World and formatted printing.
- Input-based addition.
- Age calculation.
- Average of three numbers.
- Boolean conversion.
- Shopping bill calculation.
- Temperature conversion.
- String reversal, slicing and searching.
- String replacement, splitting and joining.
- Alphanumeric checks and palindrome checks.
- Removing vowels from text.
- Grade and discount calculators.
- Number classification.
- Multiplication tables and number patterns.
- Sum of digits.
- Password checking.
- Day-of-week and choice-based `match-case` examples.
- Fibonacci recursion.
- List, tuple, set and dictionary exercises.
- Employee management using classes.
- Inheritance and polymorphism examples.
- Operator overloading with a `Point` class.
- Decorators for repetition and timing.
- Variable-length argument examples.
- Exception-handling demonstrations.

---

## 🗂️ Repository structure

The main learning folders are organized by topic:

```text
python-learning-journey-from-scratch-/
│
├── python fundamentals/
│   ├── basics/
│   ├── comments operators/
│   ├── input functions/
│   ├── type casting/
│   └── variables/
│
├── strings/
│   ├── basic/
│   ├── methods/
│   └── problems/
│
├── control-flow/
│   ├── for-loops/
│   ├── if-esle/
│   ├── match case/
│   └── while-loops/
│
├── data_structures/
│   ├── dictionaries/
│   ├── list/
│   ├── sets/
│   ├── tuples/
│   └── problems/
│
├── functions/
│   ├── basic/
│   ├── lambda/
│   ├── modules_&_pip/
│   ├── problems/
│   ├── recurssion/
│   └── types_of_arguments.py/
│
├── object oriented programming/
│   ├── introduction/
│   └── problems/
│
├── advanced python concepts/
│   ├── args_kwargs/
│   ├── decorators/
│   ├── error_handling.py/
│   ├── getters and setters/
│   ├── higher_order_functions/
│   ├── magic_dunder.py/
│   ├── static_class_methods.py/
│   └── warlus_operator/
│
├── handbooks/
├── add_color.py
├── color.py
├── simple_facts.py
└── README.md
```

The tree above is a simplified overview. The folders contain individual example files, notes and practice scripts. Some filenames preserve their original learning-stage spelling.

### Supporting files

- `add_color.py` — experiments with ANSI escape codes, terminal text colours, and a reusable `print_color()` function.
- `color.py` — shared terminal colour constants.
- `simple_facts.py` — miscellaneous Python experiments involving return types, strings, `ord()`/`chr()`, loops, tuples, argument ordering and local/global variables.
- `handbooks/` — reference PDFs and personal notes, including Python fundamentals and data-science handbooks.
- `.vscode/` — editor configuration files for the local development environment.

---

## 🛠️ Tools and environment

- **Python 3**
- **Visual Studio Code**
- **Git and GitHub**
- **Terminal / PowerShell**
- Python standard library features used throughout the examples, including `functools`.

Most scripts are standalone learning examples and use only Python's built-in functionality. Where a script imports a module, check that file for its specific dependency.

---

## ▶️ Running the examples

1. Clone the repository:

```bash
git clone https://github.com/devadi2912/python-learning-journey-from-scratch-.git
```

2. Move into the project directory:

```bash
cd python-learning-journey-from-scratch-
```

3. Run an individual Python file:

```bash
python "python fundamentals/basics/day_01_hello_world.py"
```

Because folders and filenames may contain spaces, keep the path inside quotation marks when running scripts from the terminal.

---

## 🚧 What I plan to learn next

These are future learning goals, not claims about code already present in this repository. I will mark an item complete when I have studied it and added a meaningful implementation or notes.

### Python language and programming depth
- [ ] Revisit and strengthen all existing fundamentals through independent exercises.
- [ ] Complete and organize unfinished/empty practice files.
- [ ] Strengthen nested loops and more challenging pattern problems.
- [ ] Study iterators and the iterator protocol (`iter()`, `next()`, `__iter__()`, `__next__()`).
- [ ] Study generators and `yield`.
- [ ] Study context managers and the `with` statement.
- [ ] Study file handling: reading, writing, appending and file modes.
- [ ] Work with CSV, JSON and other common data formats.
- [ ] Study modules, packages, imports and project organization in greater depth.
- [ ] Learn virtual environments and dependency management with `venv` and `pip`.
- [ ] Learn Python type hints and static type checking.
- [ ] Learn regular expressions.
- [ ] Study deeper memory management, references and mutability.
- [ ] Strengthen debugging, logging and testing with `unittest` or `pytest`.
- [ ] Practise clean code, PEP 8, documentation and reusable project structure.

### Object-oriented and advanced Python
- [ ] Revisit encapsulation and abstraction with practical examples.
- [ ] Practise multiple and multilevel inheritance.
- [ ] Explore method resolution order (MRO).
- [ ] Study composition versus inheritance.
- [ ] Explore abstract base classes and interfaces using the `abc` module.
- [ ] Study dataclasses.
- [ ] Explore descriptors and deeper property behaviour.
- [ ] Learn function and class decorators in more depth, including metadata preservation with `functools.wraps`.
- [ ] Practise custom exceptions and exception design.
- [ ] Explore concurrency: threading, multiprocessing and asynchronous programming with `asyncio`.

### Python for AI and Machine Learning
- [ ] NumPy: arrays, shapes, indexing, slicing, broadcasting and vectorized operations.
- [ ] Pandas: Series, DataFrames, filtering, grouping, merging and missing-value handling.
- [ ] Matplotlib: plotting and data visualization.
- [ ] Statistics and probability for machine learning.
- [ ] Scikit-learn: preprocessing, model training, evaluation and pipelines.
- [ ] PyTorch: tensors, autograd, datasets, dataloaders, neural networks and training loops.
- [ ] Deep learning: ANN, CNN and further architectures.
- [ ] NLP fundamentals and text preprocessing.
- [ ] Hugging Face Transformers and pretrained models.
- [ ] Embeddings, vector search and retrieval-augmented generation (RAG).

---

## 📖 Learning resources

The repository includes reference material under `handbooks/`. The code itself is the primary record of practical work; notes and handbooks are supporting references.

Useful external links can be added here as the learning path grows:

- [Python official documentation](https://docs.python.org/3/)
- [Python tutorial](https://docs.python.org/3/tutorial/)
- [NumPy documentation](https://numpy.org/doc/)
- [Pandas documentation](https://pandas.pydata.org/docs/)
- [PyTorch documentation](https://pytorch.org/docs/)

---

## 🔗 Project links

- **GitHub repository:** [Python Learning Journey — From Scratch](https://github.com/devadi2912/python-learning-journey-from-scratch-)
- **Learning notes:** [Add link here](#)
- **Project demonstrations:** [Add link here](#)
- **Future AI/ML projects:** [Add link here](#)

---

## 🌱 Progress philosophy

This repository is a learning log, not a claim that Python has been mastered. Each file captures a concept, an experiment, a question or a problem solved along the way. As the journey continues, I intend to revisit early implementations, improve code quality, and connect these fundamentals to practical AI/ML work.

Thanks for stopping by — happy coding! 🙂
