import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
         working_dir = os.path.abspath(working_directory)
         target_dir = os.path.normpath(os.path.join(working_dir, file_path))
         valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

         if not valid_target_dir:
             return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

         if not os.path.isfile(target_dir):
             return f'Error: "{file_path}" does not exist or is not a regular file'

         if not file_path.endswith(".py"):
             return f'Error: "{file_path}" is not a Python file'

         commands = ["python", target_dir]
         if args:
             commands.extend(args)
        
         childprocess_obj = subprocess.run(commands, cwd=working_directory, text=True, capture_output=True, timeout=30)

         output_string = []

         if childprocess_obj.returncode != 0:
            output_string.append(f"Process exited with code {childprocess_obj.returncode}")
         if not childprocess_obj.stdout and not childprocess_obj.stderr:
             output_string.append("No output produced")

         else:
            if childprocess_obj.stdout:
                output_string.append(f"STDOUT:\n{childprocess_obj.stdout}")
            if childprocess_obj.stderr:
                output_string.append(f"STDERR:\n{childprocess_obj.stderr}")

         final_output = "\n".join(output_string)

         return final_output
                
    except subprocess.TimeoutExpired:
     return "Error: Command timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",   
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional list of argument to pass to the python script"
                }
            },
            "required": ["file_path"],
            "additionalProperties": False
        }
    }
}