# Python History & Evolution 
# Python was created by Guido van Rossum in 1989 and released in 1991
# Named after "Monty Python's Flying Circus" comedy series
# Designed with emphasis on code readability and simplicity
# Has evolved through multiple versions: 0.9.0 (1991), 1.0 (1994), 2.0 (2000), 3.0 (2008)
# Key milestone: Python 2 reached end-of-life on January 1, 2020
# Currently, Python 3 is the primary version with active development
# Major releases: 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12 (each adding new features)

# Python Versions (Python 2 vs Python 3)
# Python 2:
#   - Released in 2000, officially retired in 2020
#   - print is a statement: print "Hello"
#   - Uses Unicode by default for strings (with u prefix)
#   - Integer division returns integer: 5/2 = 2
#   - Less strict syntax in some areas
#   - Legacy code still exists but not recommended for new projects
#
# Python 3:
#   - Released in 2008, current standard version
#   - print is a function: print("Hello")
#   - Unicode strings are default
#   - True division: 5/2 = 2.5, floor division: 5//2 = 2
#   - Cleaner, more consistent syntax
#   - Recommended for all new development
#   - Better support for modern libraries and frameworks

# Python Syntax Fundamentals
# 1. Variables: No explicit declaration needed, type determined at runtime
#    name = "Alice"  # String
#    age = 25        # Integer
#    height = 5.8    # Float
#
# 2. Data Types: int, float, str, bool, list, tuple, dict, set
#    numbers = [1, 2, 3]
#    person = {"name": "Bob", "age": 30}
#
# 3. Operators: Arithmetic (+, -, *, /, //, %, **), Comparison (==, !=, <, >), Logical (and, or, not)
#
# 4. Control Flow: if/elif/else, for loops, while loops
#    if age > 18:
#        print("Adult")
#    for i in range(5):
#        print(i)
#
# 5. Functions: Defined with 'def' keyword
#    def greet(name):
#        return f"Hello, {name}!"

# Indentation, Colons & Code Blocks
# - Indentation is MANDATORY in Python (4 spaces per level is standard)
# - Used to define code blocks instead of braces {} or keywords like 'begin/end'
# - Colons (:) indicate the start of an indented code block
# - Examples:
#
# if condition:          # Colon required
#     print("block")     # Must be indented
#     if nested:         # Another level
#         print("nested") # 8 spaces (2 levels)
#
# def function():        # Colon required
#     return value       # Indented block
#
# for item in list:      # Colon required
#     print(item)        # Indented block
#
# Incorrect indentation causes IndentationError

# Case Sensitivity, Comments & Basic Rules
# Case Sensitivity:
#   - Python is CASE SENSITIVE: name ≠ Name ≠ NAME
#   - Variables, functions, and classes must match exactly
#   - Keywords are lowercase: if, for, def, class, etc.
#
# Comments:
#   - Single-line comments: # This is a comment
#   - Multi-line comments: Can use """ """ or ''' '''
#   """
#   This is a multi-line comment
#   or docstring for functions/classes
#   """
#
# Basic Rules:
#   - Variable names: Start with letter or underscore, can contain letters/numbers/underscores
#   - Cannot use reserved keywords: if, else, for, while, def, class, return, etc.
#   - Names should be descriptive: student_age not sa
#   - Constants typically use UPPER_CASE: MAX_SIZE = 100

# Python vs C, Java, JavaScript
# Python:
#   - Dynamically typed (types checked at runtime)
#   - Interpreted language (code executed line-by-line)
#   - Simple, readable syntax (easy learning curve)
#   - Slower execution compared to compiled languages
#   - Great for data science, ML, automation, web development
#   - Example: print("Hello")
#
# C:
#   - Statically typed (types must be declared)
#   - Compiled language (compiled to machine code)
#   - Low-level access (manual memory management)
#   - Faster execution
#   - Complex syntax, steep learning curve
#   - Example: printf("Hello");
#
# Java:
#   - Statically typed (types must be declared)
#   - Compiled to bytecode, runs on JVM (Just-In-Time compilation)
#   - Object-oriented, verbose syntax
#   - Platform independent ("Write once, run anywhere")
#   - Strong typing, exception handling
#   - Example: System.out.println("Hello");
#
# JavaScript:
#   - Dynamically typed
#   - Interpreted language (runs in browsers/Node.js)
#   - Prototypal inheritance (not class-based traditionally)
#   - Asynchronous programming (callbacks, promises, async/await)
#   - Primary language for web frontend development
#   - Example: console.log("Hello");

# Dynamic Typing, Interpreted Languages & GIL
# Dynamic Typing:
#   - Variables don't need type declaration
#   - Type is determined at runtime
#   - Type can change during execution:
#       x = 5          # x is int
#       x = "hello"    # x is now str
#       x = [1, 2, 3]  # x is now list
#   - Advantages: Faster development, flexible code
#   - Disadvantages: Type errors caught at runtime, less IDE support
#
# Interpreted Languages:
#   - Code executed directly without compilation to machine code
#   - Interpreter reads and executes code line-by-line (or bytecode in Python's case)
#   - Slower than compiled languages
#   - More flexible and easier to debug
#   - Python uses a bytecode compiler (.pyc files) and CPython interpreter
#   - Python source → bytecode → interpreter executes
#
# GIL (Global Interpreter Lock):
#   - Python mechanism that allows only one thread to execute Python code at a time
#   - Present in CPython (standard Python implementation)
#   - Prevents true parallel processing with threads
#   - Necessary for memory management in CPython
#   - Limitations: Multi-threading in Python doesn't give performance boost
#   - Solutions: Use multiprocessing, asyncio, or alternative implementations (Jython, IronPython)
#   - Example problem:
#       import threading
#       # Multiple threads won't run truly in parallel due to GIL
#       thread1 = threading.Thread(target=function)
#       thread2 = threading.Thread(target=function)

# Why Python Is Popular & Industry Usage
# Popularity Reasons:
#   1. Readability: Simple, English-like syntax
#   2. Easy to Learn: Low barrier to entry, great for beginners
#   3. Versatile: Works for multiple domains (web, data science, automation, etc.)
#   4. Rich Ecosystem: Massive libraries (NumPy, Pandas, Django, Flask, etc.)
#   5. Community: Large, active community with extensive documentation
#   6. Rapid Development: Quick to write and test code
#   7. Platform Independent: Run on Windows, Mac, Linux
#   8. Open Source: Free to use and modify
#
# Industry Usage:
#   1. Data Science & Analytics: NumPy, Pandas, Matplotlib
#   2. Machine Learning & AI: TensorFlow, PyTorch, Scikit-learn
#   3. Web Development: Django, Flask, FastAPI
#   4. Automation & Scripting: Task automation, DevOps
#   5. Scientific Computing: Research, simulations
#   6. Fintech: Financial analysis, trading bots
#   7. Education: Teaching programming concepts
#   8. Game Development: Pygame, some indie games
#   9. Desktop Applications: PyQt, Tkinter
#   10. Cloud & DevOps: AWS Lambda, Google Cloud Functions, deployment scripts
#
# Companies using Python:
#   - Google, Meta (Facebook), Netflix, Spotify, Instagram
#   - Dropbox, Pinterest, Uber, Airbnb
#   - Data science teams across all major tech companies
#   - Financial institutions for data analysis
#   - Government agencies and research institutions
