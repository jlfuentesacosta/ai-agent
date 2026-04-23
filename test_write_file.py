from posix import write
from functions.write_file import write_file

def main():
    tests = {
        "lorem": ("calculator/lorem.txt", "wait, this isn't lorem ipsum"),
        "morelorelm":("calculator/pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        "calculator":("/tmp/temp.txt", "this should not be allowed"),
    }


    for (k, v) in tests.items():
        print("-"*80)
        print(f"Result for {k} directory:")
        print(write_file("calculator", v[0], v[1]))
        print("-"*80)




if __name__ == "__main__":
    main()
