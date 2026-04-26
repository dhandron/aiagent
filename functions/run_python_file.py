import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.normpath(os.path.join(absolute_working_directory, file_path))
    valid_target_dir = os.path.commonpath([absolute_working_directory, absolute_file_path]) == absolute_working_directory

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(absolute_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path[-3:] != '.py':
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        command = ["python3", absolute_file_path]
        if args:   
            command.extend(args)
        output = subprocess.run(command, 
                                cwd=absolute_working_directory, 
                                capture_output=True,
                                text=True,
                                timeout=30)
        
        output_string = ''
        if output.returncode !=0:
            output_string += "Process exited with code X.  "
        if (not output.stdout) and (not output.stderr):
            output_string += "No output produced.  "
        if output.stdout:
            output_string += f"STDOUT: {output.stdout}.  "
        if output.stderr:
            output_string += f"STDERR: {output.stderr}.  "

        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file located at a specified filepath relative to the working directory, returning the output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments to be passed when calling function.",
            ),
        },
    ),
)