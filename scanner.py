import hashlib
from collections import defaultdict
from pathlib import Path


def main():
    folder_text = input("Enter the folder path to scan: ").strip()
    if not folder_text:
        print("Please enter a folder path.")
        return

    folder = Path(folder_text).expanduser()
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
    files_by_size = defaultdict(list)
    for path in mod_files:
        print(path.resolve())
        files_by_size[path.stat().st_size].append(path)

    duplicate_groups = []
    for same_size_files in files_by_size.values():
        if len(same_size_files) < 2:
            continue

        files_by_hash = defaultdict(list)
        for path in same_size_files:
            with path.open("rb") as mod_file:
                file_hash = hashlib.file_digest(mod_file, "sha256").hexdigest()
            files_by_hash[file_hash].append(path)

        duplicate_groups.extend(
            group for group in files_by_hash.values() if len(group) > 1
        )

        print(f"\nFound {len(duplicate_groups)} duplicate group(s).")
    for group_number, group in enumerate(duplicate_groups, start=1):
        print(f"\nDuplicate group {group_number}")
        for file_number, path in enumerate(group, start=1):
            print(f"{file_number}. {path.resolve()}")

        choices = {str(number): path for number, path in enumerate(group, start=1)}
        while True:
            choice = input("Enter the number of the copy to keep, or S to skip: ").strip()
            if choice.lower() == "s":
                print("Skipped this group.")
                break
            if choice in choices:
                print(f"Selected to keep: {choices[choice].resolve()}")
                break
            print("Enter one of the listed numbers or S.")
    for number, group in enumerate(duplicate_groups, start=1):
        print(f"\nDuplicate group {number}")
        for path in group:
            print(path.resolve())


if __name__ == "__main__":
    main()
