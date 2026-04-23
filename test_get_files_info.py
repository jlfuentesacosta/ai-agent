from functions.get_files_info import get_files_info

def main():
    tests = {
        "current": ".",
        "pkg": "pkg",
        "/bin": "/bin",
        "../": "../",
    }


    for (k, v) in tests.items():
        print(f"Result for {k} directory:")
        print(get_files_info("calculator", v))
        print("-"*80)




if __name__ == "__main__":
    main()
