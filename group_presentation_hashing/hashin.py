import hashlib
from tkinter import Tk, filedialog


def get_hash_algorithm():
    algorithms = {
        "1": ("md5", "MD5 Family"),
        "2": ("sha1", "SHA-1 Family"),
        "3": ("sha224", "SHA-2 Family"),
        "4": ("sha256", "SHA-2 Family"),
        "5": ("sha384", "SHA-2 Family"),
        "6": ("sha512", "SHA-2 Family"),
        "7": ("sha3_224", "SHA-3 Family"),
        "8": ("sha3_256", "SHA-3 Family"),
        "9": ("sha3_384", "SHA-3 Family"),
        "10": ("sha3_512", "SHA-3 Family")
    }

    print("Select Hash Algorithm:")
    for key, (algo, family) in algorithms.items():
        print(f"{key}. {algo.upper()} ({family})")

    choice = input("Enter choice: ")

    if choice not in algorithms:
        print("Invalid choice.")
        return None, None

    return algorithms[choice]


def hash_text(text, algorithm):
    hasher = hashlib.new(algorithm)
    hasher.update(text.encode())
    return hasher.hexdigest()


def hash_file(file_path, algorithm):
    hasher = hashlib.new(algorithm)

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            hasher.update(chunk)

    return hasher.hexdigest()


def select_file():
    root = Tk()
    root.withdraw()
    root.attributes('-topmost', True)

    file_path = filedialog.askopenfilename(
        title="Select a File",
        filetypes=[("All Files", "*.*")]
    )

    root.destroy()

    return file_path


def main():
    algorithm, family = get_hash_algorithm()

    if not algorithm:
        return

    print(f"\nSelected Algorithm: {algorithm.upper()}")
    print(f"Hash Family: {family}")

    print("\nSelect Input Type:")
    print("1. Input Text")
    print("2. Select File")

    option = input("Enter choice: ")

    if option == "1":
        text = input("Enter text: ")
        result = hash_text(text, algorithm)

    elif option == "2":

        file_path = select_file()

        if not file_path:
            print("No file selected.")
            return

        print("Selected file:", file_path)

        result = hash_file(file_path, algorithm)

    else:
        print("Invalid option.")
        return

    print(f"\nAlgorithm: {algorithm.upper()}")
    print(f"Family: {family}")
    print("Hash Value:")
    print(result)


if __name__ == "__main__":
    main()