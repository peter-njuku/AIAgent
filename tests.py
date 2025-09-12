from functions.get_files_info import run_python_file

if __name__ == "__main__":
    result = run_python_file("calculator", "calculator/main.py")
    print(result)

    result = run_python_file("calculator", "calculator/main.py", ["3 + 5"])
    print(result)

    result = run_python_file("calculator", "calculator/tests.py")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print(result)

    result = run_python_file("calculator", "calculator/neverexists.py")
    print(result)
