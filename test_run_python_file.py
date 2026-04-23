from posix import write
from functions.run_python_file import run_python_file

def main():
    tests = {
        "main in calculator": ("calculator", "main.py"),
        "main in calculator and sum": ("calculator", "main.py", ["3 + 5"]),
        "tests in calculator": ("calculator", "tests.py"),
        "out of bounds": ("calculator", "../main.py"),
        "non existent": ("calculator", "nonexistent.py"),
        "lorem?": ("calculator", "lorem.txt"),
    }


    for (k, v) in tests.items():
        print("-"*80)
        print(f"Result for '{k}' test:")
        print(run_python_file(*v))
        print("-"*80)
        print("\n")




if __name__ == "__main__":
    main()
