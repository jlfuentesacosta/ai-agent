import os

def write_file(working_directory, file_path, content):
    try:
        wd = os.path.abspath(working_directory)
        fp = os.path.abspath(file_path)
        within_working_dir = os.path.commonpath([wd, fp]) == wd

        if not within_working_dir:
            raise Exception(f'Error: Cannot write to "{fp}" as it is outside the permitted working directory')

        if os.path.isdir(fp):
            raise Exception(f'Error: Cannot write to "{fp}" as it is a directory')

        if not os.path.isfile(fp):
            parent_dir = os.path.normpath(
                os.path.join(
                    fp, ".."
                )
            )
            os.makedirs(parent_dir, exist_ok=True)

        print(f"about to write in:\n\t-> {fp}")
        with open(fp, "w") as f:
            f.write(content)

            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e:
        print(f'Error: {e}')
