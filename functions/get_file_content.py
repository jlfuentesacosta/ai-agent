import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        wd = os.path.abspath(working_directory)
        fp = os.path.abspath(file_path)
        within_working_dir = os.path.commonpath([wd, fp]) == wd

        if not within_working_dir:
            raise Exception(f'Cannot read "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(fp):
            raise Exception(f'File not found or is not a regular file: "{file_path}"')

        print(f"Opening {fp}")
        with open(fp, "r") as f:
            content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            print(content)



    except Exception as e:
        print(f"Error: {e}")


