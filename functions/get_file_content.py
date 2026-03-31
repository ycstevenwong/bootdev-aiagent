import os
from config import MAX_CHARS
from google.genai import types
def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        with open(target_dir, 'r', encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return(content)
    except Exception as e:
        return(e)

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            raise Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir):
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, 'w', encoding="utf-8") as file:
            file.write(content)

        return(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
        print(e)


schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file content in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to find the file from, relative to the working directory",
            ),
        },
    ),
)

schema_wrtie_file = types.FunctionDeclaration(
    name="write_file",
    description="Write file in a specified directory relative to the working directory with the content provided",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to find the file from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to be written in the file",
            ),
        },
    ),
)