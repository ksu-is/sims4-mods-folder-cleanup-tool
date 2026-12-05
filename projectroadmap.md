# Project Roadmap

## Sprint 1 reference evaluation

**Repository:** [ghively/sims4-mod-manager](https://github.com/ghively/sims4-mod-manager)

**Findings from the documentation:** The reference app uses SHA-256 to compare the contents of incoming mod files with previously installed files. A matching file is flagged and skipped. Comparing contents is useful for this project because two files can be exact copies even when their names differ.

**How this applies to my project:** I plan to scan files already in the Mods folder and group them by content. The player will see the groups and decide which files to move. I plan to record both the original and quarantine paths so the player can restore a copy later.

**Source review and run attempt:** The two files I focused on for this review were dedupe.py and installer.py. The first file uses SHA-256 to compare what’s inside each mod file, and the second uses that result to skip copies of mods that were already installed.

With help from ChatGPT, I checked how the duplicate detection works using three sample files. Two had the same contents but different names, and the third had different contents. The two copies matched, and the third file came back with a different result. ChatGPT also tried starting the full app with python -m sims_mod_manager.main, but it stopped because PySide6 was missing in the test environment. The duplicate-checking function ran on its own.

I want to use the same idea in my project to scan files players already have in their Mods folder. My app will show where each copy is saved so the player can choose which one to keep and move the extras to a folder where they can restore them later.

## Next sprint

- [ ] **Amaiya Thornton** — Clone the reference repository, trace where it hashes and compares mod files, and record the result of a launch attempt.
- [ ] **Amaiya Thornton** — Write a recursive scanner for `.package` and `.ts4script` files in a selected test folder.
- [ ] **Amaiya Thornton** — Group candidates by size and SHA-256 hash. Test renamed copies and files with the same name but different contents.
- [ ] **Amaiya Thornton** — Display the full paths in each duplicate group and let the player select the copy to keep.
- [ ] **Amaiya Thornton** — Move selected extras to a quarantine folder after confirmation, record their original paths, and test restoring without overwriting a file.
