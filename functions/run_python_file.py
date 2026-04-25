import os
import subprocess
import time
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd, file_path))
        within_working_dir = os.path.commonpath([wd, target_dir]) == wd

        if not within_working_dir:
            raise Exception(f'Cannot execute "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(target_dir):
            raise Exception(f'"{file_path}" does not exist or is not a regular file')

        if not target_dir.endswith('.py'):
            raise Exception(f'"{file_path}" is not a Python file')


        # Change dir
        change_dir = ["cd", f"{wd}"]
        completed_process = subprocess.run(change_dir)

        # Run the python command
        pycommand = ["python", target_dir]
        if not args == None:
            pycommand.extend(args)
        
        completed_process = subprocess.run(pycommand, capture_output=True, text=True, timeout=30)
        returncode = completed_process.returncode
        py_stdout = completed_process.stdout
        py_stderr = completed_process.stderr
        output_str = ""
        if not returncode == 0:
            output_str += f"Process exited with exit code {returncode}. "
        if not py_stdout and not py_stderr:
            output_str += f"No output produced. "
        output_str += f"STDOUT: {py_stdout}"
        output_str += f"STDERR: {py_stderr}"

        return output_str

    except Exception as e:
        print(f"Error: executing Python file: {e}")


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Use to run python scripts. For example: run main.py, run tests.py, run anything.py, etc",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path of the script to run, relative to the working directory.",
            ),
                "args": types.Schema(
                    type=types.Type.ARRAY,
                    description="Optional list of arguments to pass to the Python script",
                    items= types.Schema(
                        type=types.Type.STRING,
                ),
            ),
        },
        required = ["file_path"],
    ),
)
