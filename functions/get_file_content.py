import os
from google import genai
from google.genai import types

from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.normpath(os.path.join(absolute_working_directory, file_path))
    valid_target_file = os.path.commonpath([absolute_working_directory, absolute_file_path]) == absolute_working_directory
    
    if not valid_target_file:
        return f'Error: Cannot read "{absolute_file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(absolute_file_path):
        return f'Error: "{file_path}" is not a file'

    with open(absolute_file_path, "r") as f:
        file_content_string = f.read(MAX_CHARS)
        
 #      if f.read stopped after MAX_CHARS characters, f.read(1) will be the next character. 
        if f.read(1): 
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    
    return file_content_string

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the text im a file.  Only the first MAX_CHARS characters are returned",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Read text from a file.  (Text is truncated after MAC_CHARS characters.)",
            ),
        },
    required = ["file_path"]
    ),
)
