import os
from google.genai import types


def write_file(working_directory, file_path, content):
    base = os.path.realpath(os.path.abspath(working_directory))
    target = os.path.realpath(os.path.abspath(os.path.join(base, file_path)))
    
    if os.path.commonpath([base, target]) != base: 
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        parent_dir = os.path.dirname(target)
        if not os.path.exists(parent_dir):
            os.makedirs(parent_dir, exist_ok=True)

        with open(target, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content into the file at the given file path, constrained to the working directory. If the file does not exist, this creates it to write to.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The location of the file that the content should be written to, relative to the working directory."),
                "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file at the given file path. ",
            ),
        },
    ),
)





    