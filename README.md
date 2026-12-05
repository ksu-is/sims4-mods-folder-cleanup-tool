# Sims 4 Mods Folder Cleanup Tool

**Author:** Amaiya Thornton  
**Course:** Application Development I, Section W02  
**Status:** Sprint 1 planning

I want to build a Python app that helps Sims 4 players clean up their Mods folder. It will scan the folder and its subfolders for exact copies, even when the copies have different names. Players will be able to see each file's location, choose which copy to keep, and move the extras to a quarantine folder so they can restore them later.

## Planned features

- Let the player select a Mods folder and scan for `.package` and `.ts4script` files.
- Compare file contents and show matching files together with their full paths.
- Let the player choose the copy to keep and confirm which extras to move.
- Record the original locations so selected files can be restored without overwriting existing files.

## Reference project

[ghively/sims4-mod-manager](https://github.com/ghively/sims4-mod-manager) is a Python desktop app with content-based duplicate detection. I plan to apply the same general idea to files already in the player's Mods folder.
