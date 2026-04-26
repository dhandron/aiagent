import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_directory = os.path.normpath(os.path.join(absolute_working_directory, directory))
    valid_target_dir = os.path.commonpath([absolute_working_directory, absolute_directory]) == absolute_working_directory

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(absolute_directory):
        return f'Error: "{directory}" is not a directory'

    
    contents = os.listdir(absolute_directory)

    output = []
    for item in contents:
        location = os.path.join(absolute_directory, item)
        size = os.path.getsize(location)
        dir = os.path.isdir(location)
        output.append(f" - {item}: file_size={size} bytes, is_dir={dir}")

    formatted_output = '\n'.join(output)

    return formatted_output

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
