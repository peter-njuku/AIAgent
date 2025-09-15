from functions.get_files_info import run_python_file, get_file_content, write_file, get_files_info

if __name__ == "__main__":
    result = get_file_content(**{'working_directory': '.','file_path': 'main.py'})
    print(result)

    result = write_file(**{'working_directory':'.','file_path': 'main.txt', 'content': 'hello'})
    print(result)

    result = run_python_file(**{'working_directory':'calculator','file_path': 'calculator/main.py'})
    print(result)

    result = get_files_info(**{'working_directory':'calculator','directory': 'calculator/pkg'})
    print(result)
