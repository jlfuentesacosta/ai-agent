import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd, file_path))
        within_working_dir = os.path.commonpath([wd, target_dir]) == wd

        if not within_working_dir:
            raise Exception(f'Cannot read "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(target_dir):
            raise Exception(f'File not found or is not a regular file: "{file_path}"')

        print(f"Opening {target_dir}")
        out_str = []
        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            print(content)
            out_str.append(content)

        return "\n".join(out_str)



    except Exception as e:
        print(f"Error: {e}")

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
