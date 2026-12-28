import os
from config import MAX_READ_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, file_path))
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, 'r') as file:
            content = file.read(MAX_READ_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_READ_CHARS} characters]'

            return content
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Retrieves all the contents of a file, up to 10000 chars, it truncates the file contents, when it's more that 10000 chars",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",   
                }
            },
            "required": ["file_path"],
            "additionalProperties": False
        }
    }
}