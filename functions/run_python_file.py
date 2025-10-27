import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    base = os.path.realpath(os.path.abspath(working_directory))
    target = os.path.realpath(os.path.abspath(os.path.join(base, file_path)))
    
    if os.path.commonpath([base, target]) != base: 
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target):
        return f'Error: File "{file_path}" not found.'
    if not target.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        sub_process_args = ["python3", target, *args]
        completed_process = subprocess.run(sub_process_args, capture_output=True, cwd=base, timeout=30)
        result = ""
        if completed_process.stdout:
            result += "STDOUT:\n" + completed_process.stdout.decode()
        if completed_process.stderr:
            if result:
                result += "\n"
            result += "STDERR:\n" + completed_process.stderr.decode()
        if completed_process.returncode != 0:
            if result:
                result += "\n"
            result += f"Process exited with exit code {completed_process.returncode}"
        if result == "":
            return "No output produced"
        return result
    except Exception as e:
        return f"Error, executing python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a .py file with optional CLI args. Paths are relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the .py file to execute."),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of strings of CLI arguments to be passed into the script.",
            ),
        },
        required=["file_path"],
    ),
)
