import os
from functions.get_file_content import get_file_content

def main():
    test_dict = {
        "lorem":"calculator/lorem.txt",
        "main.py":"calculator/main.py",
        "pkg/calculator.py":"./calculator/pkg/calculator.py",
        "bincat":"/bin/cat",
        "ne":"calculator/pkg/does_not_exist.py",
    }

    for (k,v) in test_dict.items():
        print(f"Currently testing: {k}")
        get_file_content("calculator", v)


if __name__ == "__main__":
    main()

