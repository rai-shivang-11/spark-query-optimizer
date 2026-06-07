## Python Dataclasses & Type Hints: Cheat Sheet

## Q1: What is a @dataclass and why use it?

* Answer: It is a class decorator (introduced in Python 3.7) that automatically writes repetitive blueprint methods (__init__, __repr__, __eq__) for classes that exist mostly to store data. It saves time and removes code clutter.

## Q2: How can a decorator be used on a class if it is normally used on a function?

* Answer: In Python, a decorator is just a "callable" object that accepts a target, modifies it, and returns it.
* Behind the scenes: Placing @decorator over class MyClass: instantly translates to MyClass = decorator(MyClass).
   * The decorator intercepts the raw class, reads its configuration, injects methods directly into the class dictionary, and returns the upgraded class object.

## Q3: Is variable: type syntax exclusive to dataclasses?

* Answer: No. This syntax is called a type hint (or type annotation). Introduced in Python 3.5, it can be used anywhere in Python—on standalone variables, inside regular function arguments, or within standard classes.

## Q4: Does Python enforce type hints at runtime?

* Answer: No. Python is strictly a dynamically typed language. The Python interpreter treats type hints like passive comments at runtime. Passing a string like "hello" to an int field will execute perfectly fine without crashing. They are strictly meant for developer readability and static code analysis tools (like Mypy).

## Q5: How does @dataclass use type hints differently than a normal class?

* Answer: While regular Python classes ignore type hints, the @dataclass decorator actively hacks into them. It reads Python's hidden __annotations__ dictionary to discover your fields. If you define a variable without a type hint (e.g., priority = 1), the dataclass decorator will completely ignore it and omit it from the auto-generated constructor.

## Q6: What does Optional[int] mean?

* Answer: It is a type hint imported from the typing module indicating that a variable can either hold a whole number (int) or it can be completely empty (None). It is a clean shorthand for Union[int, None]. In Python 3.10+, you can write this natively as int | None.

## Q7: If a field is typed as Optional[int], does it automatically default to None?

* Answer: No. A type hint only states what data is allowed; it never sets a default value. If you omit = None, the field remains a strict, mandatory argument in the constructor. If you leave it out when instantiating the class, Python will throw a TypeError.

## Q8: What is the rule for ordering required vs. optional fields in a dataclass?

* Answer: Python strictly dictates that all mandatory fields (no default values) must come first, followed by all optional fields (with default values). Mixing them up will cause a syntax crash.

## Q9: What is the purpose of the field() function?

* Answer: The basic variable: type = value syntax only allows you to set a basic default value. If you need advanced behavior configuration—such as hiding a field from prints, removing it from logic comparisons, or safely initializing mutable objects like lists—you must use field().

## Q10: What does repr=False do, and why is it critical for tree nodes?

* Answer: Setting repr=False hides that specific field from being printed when you call print(object) or check its string representation.
* The Crucial Use Case: In parent-child relationships (like trees or graphs), a child points to its parent and a parent points to its children. If you print a node with repr=True, Python enters an infinite printing loop searching between child and parent, instantly crashing your system with a RecursionError. Setting repr=False on the parent pointer safely cuts this cycle.