import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_file_path is not True:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        result_output = []
        if result.returncode != 0:
            result_output.append(f"Process exited with code {result.returncode}")
        if not result.stderr and not result.stdout:
            result_output.append("No output produced")
        if result.stdout:
            result_output.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            result_output.append(f"STDERR: {result.stderr}")
        result_output = "\n".join(result_output)
        return result_output
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to a specific file relative to the working directory"
                },
                "args": {
                    "type": "array",
                    "description": "A list of parameters that tell the command line what to add to the Python script being run.",
                    "items": {
                        "type": "string",
                    }
                }
            },
            "required": ["file_path"]
        }
    }
}
