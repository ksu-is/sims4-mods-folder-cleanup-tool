# Project Roadmap

## Sprint 1 reference evaluation

**Repository:** [ghively/sims4-mod-manager](https://github.com/ghively/sims4-mod-manager)

**Findings from the documentation:** The reference app uses SHA-256 to compare the contents of incoming mod files with previously installed files. A matching file is flagged and skipped. Comparing contents is useful for this project because two files can be exact copies even when their names differ.

**How this applies to my project:** I plan to scan files already in the Mods folder and group them by content. The player will see the groups and decide which files to move. I plan to record both the original and quarantine paths so the player can restore a copy later.

**Source review and run attempt:** Pending my own review and test. The reference app documents Windows and Python 3.10+ as requirements. After my attempt, I will record which source files I read, the command I tried, what happened, and what I learned about using the approach in my project.

## Next sprint

- [ ] **Amaiya Thornton** — Clone the reference repository, trace where it hashes and compares mod files, and record the result of a launch attempt.
- [ ] **Amaiya Thornton** — Write a recursive scanner for `.package` and `.ts4script` files in a selected test folder.
- [ ] **Amaiya Thornton** — Group candidates by size and SHA-256 hash. Test renamed copies and files with the same name but different contents.
- [ ] **Amaiya Thornton** — Display the full paths in each duplicate group and let the player select the copy to keep.
- [ ] **Amaiya Thornton** — Move selected extras to a quarantine folder after confirmation, record their original paths, and test restoring without overwriting a file.
