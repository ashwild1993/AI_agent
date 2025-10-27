import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_path = os.path.abspath(working_directory)
    abs_target = os.path.abspath(os.path.join(abs_path, directory))
    if not (abs_target == abs_path or abs_target.startswith(abs_path + os.sep)): 
        return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

    if not os.path.isdir(abs_target):
        return(f'Error: "{directory}" is not a directory')
    
    contents = sorted(os.listdir(abs_target))
    contents_list = []
    try:
        for i in contents:
            p = os.path.join(abs_target, i)
            file_size = os.path.getsize(p)
            is_dir = os.path.isdir(p)
            details = f"- {i}: file_size={file_size} bytes, is_dir={is_dir}"
            contents_list.append(details)
        return "\n".join(contents_list)
    except Exception as e:
        return f"Error: {e}"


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
