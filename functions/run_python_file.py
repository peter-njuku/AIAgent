import os
import subprocess
from google.genai import types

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
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python files in the specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory.",
            ),
        },
        required=["file_path"]
    ),
)