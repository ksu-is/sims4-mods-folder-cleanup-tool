from pathlib import Path


def main():
    folder = Path(input("Enter the folder path to scan: ").strip()).expanduser()

    if not folder.is_dir():
        print("That folder could not be found.")
        return

    mod_extensions = {".package", ".ts4script"}
    mod_files = sorted(
        path
        for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in mod_extensions
    )

    print(f"\nFound {len(mod_files)} mod file(s).")
    for path in mod_files:
        print(path.resolve())


if __name__ == "__main__":
    main()
