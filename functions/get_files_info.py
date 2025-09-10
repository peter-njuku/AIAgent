import os 

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(directory)
    if not abs_directory.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    results = ""
    contents = os.listdir(abs_directory)
    for content in contents:
        content_path = os.path.join(abs_working_dir, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        results = f'{content}: file_size= {size}, is_dir = {is_dir}\n'
    return results