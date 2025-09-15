import os
from google.genai import types 
from config import MAX_CHARS, WORKING_DIR
import subprocess

def get_files_info(working_directory, directory="."):
    try:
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
            results += f'{content}: file_size= {size}, is_dir = {is_dir}'
        return results
    except Exception as e:
        return f'Error: {e}'



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

