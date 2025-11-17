import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    if os.path.isabs(file_path):
        candidate_path = os.path.abspath(file_path)
    else:
        candidate_path = os.path.abspath(os.path.join(working_directory, file_path))

    base = os.path.abspath(working_directory)
    relative_path = os.path.relpath(candidate_path, base)
    if relative_path == ".." or relative_path.startswith(".." + os.sep):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        os.makedirs(os.path.dirname(candidate_path), exist_ok=True)
        with open(candidate_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type="object",
        properties={
            "file_path": types.Schema(
                type="string",
                description="Write or overwrite files"
            )
        }
    )
)
