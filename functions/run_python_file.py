import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_dir):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not target_dir.endswith(".py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')
        
        command = ["python", target_dir]
        if args != None:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_parts = []

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        if not result.stdout.strip() and not result.stderr.strip():
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT: {result.stdout.strip()}")
            if result.stderr:
                output_parts.append(f"STDERR: {result.stderr.strip()}")

        print ("\n".join(output_parts))
    except Exception as e:
        print(f"Error: executing Python file: {e}")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute python file relative to the working directory with optional argument",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to find the file from, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="argument to pass to the python file for execution",
            ),
        },
    ),
)