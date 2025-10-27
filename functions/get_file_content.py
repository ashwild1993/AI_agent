import os
from settings import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    base = os.path.realpath(os.path.abspath(working_directory))
    target = os.path.realpath(os.path.abspath(os.path.join(base, file_path)))

    if os.path.commonpath([base, target]) != base: 
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target, "r") as f:
            file_content_string = f.read(MAX_CHARS + 1)
        if len(file_content_string) <= MAX_CHARS:
            return file_content_string
        return file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The location of the file from which the content should be retrieved, relative to the working directory.",
            ),
        },
    ),
)