import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.normpath(os.path.join(absolute_working_directory, file_path))
    valid_target_file = os.path.commonpath([absolute_working_directory, absolute_file_path]) == absolute_working_directory
    
    if not valid_target_file:
        return f'Error: Cannot read "{absolute_file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(absolute_file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    parent_directory = os.path.dirname(absolute_file_path)
    os.makedirs(parent_directory, exist_ok=True)
    with open(absolute_file_path, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text to be written to file.",
            ),
        },
    required = ["file_path", "content"]
    ),
)