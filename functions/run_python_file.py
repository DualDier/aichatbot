import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    if os.path.isabs(file_path):
        candidate_path = os.path.abspath(file_path)
    else:
        candidate_path = os.path.abspath(os.path.join(working_directory, file_path))
    base = os.path.abspath(working_directory)
    relative_path = os.path.relpath(candidate_path, base)
    if relative_path == ".." or relative_path.startswith(".." + os.sep):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(candidate_path) == False:
        return f'Error: File "{file_path}" not found.'
    if not candidate_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        cmd = ["python", relative_path, *list(args)]
        completed = subprocess.run(
            cmd,
            timeout=30,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=working_directory,
            text=True,
        )
        parts = []
        if completed.stdout:
            parts.append(f"STDOUT:\n{completed.stdout}")
        if completed.stderr:
            parts.append(f"STDERR:\n{completed.stderr}")
        if completed.returncode != 0:
            parts.append(f"Process exited with code {completed.returncode}")

        return "\n".join(parts) if parts else "No output produced."
    except Exception as e:
        return f'Error: executing Python file: {e}'
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type="object",
        properties={
            "file_path": types.Schema(
                type="string",
                description="Execute Python files with optional arguments"
            )
        }
    )
)
    
        
        