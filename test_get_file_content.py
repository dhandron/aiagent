from functions.get_file_content import get_file_content

print("Output for main.py::")
print(get_file_content("calculator", "main.py"))

print("---------------\nOutput for pkg/calculator.py::")
print(get_file_content("calculator", "pkg/calculator.py"))

print("---------------\nOutput for /bin/cat::")
print(get_file_content("calculator", "/bin/cat") )

print("---------------\nOutput for pkg/does_not_exist.py::")
print(get_file_content("calculator", "pkg/does_not_exist.py"))