from functions.run_python_file import run_python_file

foo = run_python_file("calculator", "main.py")
print(foo)

foo = run_python_file("calculator", "main.py", ["3 + 5"])
print(foo)

foo = run_python_file("calculator", "tests.py")
print(foo)

foo = run_python_file("calculator", "../main.py")
print(foo)

foo = run_python_file("calculator", "nonexistent.py")
print(foo)

foo = run_python_file("calculator", "lorem.txt")
print(foo)

