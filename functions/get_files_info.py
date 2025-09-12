import os 
from config import MAX_CHARS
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
            results += f'{content}: file_size= {size}, is_dir = {is_dir}\n'
        return results
    except Exception as e:
        return f'Error: {e}'
    
def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(file_path)
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        is_file = os.path.isfile(file_path)
        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_file_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
        if len(content) > MAX_CHARS:
            truncated_content = content[:MAX_CHARS]
            truncated_content += f'\n[...File "{file_path}" truncated at {MAX_CHARS}]'
            return truncated_content
        return content

    except Exception as e:
        return f'Error: {e}'
    
def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
    parent_dir = os.path.dirname(abs_file_path)
    if not os.path.exists(abs_file_path):
        os.makedirs(parent_dir, exist_ok=True)
    
    try:
        with open(abs_file_path, "w", encoding="utf-8", errors="replace") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed = subprocess.run(
             ["python3", abs_file_path, *args],
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30
        )
        output = ""
        if completed.stdout:
            output += f"STDOUT:\n{completed.stdout}"
        if completed.stderr:
            output += f"\nSTDERR:\n{completed.stderr}"
        if completed.returncode != 0:
            output += f"\nProcess exited with code {completed.returncode}"
        if not completed.stdout and not completed.stderr:
            return "No output produced."
        return output.strip()
    
    except subprocess.TimeoutExpired:
        return f'Error: Execution of "{file_path}" timed out after 30 seconds.'
    
    except Exception as e:
        return f"Error: {e}"
    
    