import os
from config import MAX_CHARS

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
        print(content)
    except Exception as e:
        print(e)

def write_file(working_directory, file_path, content):
    try:
        os.makedirs(file_path, exist_ok=True)
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            raise Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir):
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        with open(target_dir, 'w', encoding="utf-8") as file:
            file.write(content)

        print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
        print(e)
    