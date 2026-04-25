import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd, file_path))
        within_working_dir = os.path.commonpath([wd, target_dir]) == wd

        if not within_working_dir:
            raise Exception(f'Error: Cannot write to "{target_dir}" as it is outside the permitted working directory')

        if os.path.isdir(target_dir):
            raise Exception(f'Error: Cannot write to "{target_dir}" as it is a directory')

        if not os.path.isfile(target_dir):
            parent_dir = os.path.normpath(
                os.path.join(
                    target_dir, ".."
                )
            )
            os.makedirs(parent_dir, exist_ok=True)

        print(f"about to write in:\n\t-> {target_dir}")
        with open(target_dir, "w") as f:
            f.write(content)

            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e:
        print(f'Error: {e}')


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=f"Write in a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path of the file that will be written.",
            ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="Content that will be written in the file.",
            ),
        },
    ),
)
