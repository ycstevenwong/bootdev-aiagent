import os
from google.genai import types
def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(target_dir):
            raise Exception(f'"{target_dir}" is not a directory')
        contents = os.listdir(target_dir)
        results = []
        for content in contents:
            size = os.path.getsize(target_dir + "/" + content)
            is_dir = os.path.isdir(target_dir + "/" + content)
            results.append(f"{content}: file sizes={size}, is_dir={is_dir}")
        return results
    except Exception as e:
        print(f"Error: {e}")
    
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