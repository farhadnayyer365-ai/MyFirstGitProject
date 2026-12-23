# Essential Git and GitHub Learning Notes

The following Git commands are essential for managing a project using Git and GitHub.

**All commands can be executed in the VS Code terminal.**

## 1. Save and upload local changes to GitHub

1. `git status` – Check the current project status and identify modified files.
2. `git add .` – Stage all changes in the current project.
3. `git commit -m "Update project files"` – Save the staged changes with a descriptive message.
4. `git push origin main` – Upload local commits to the `main` branch on GitHub.

## 2. Download changes from GitHub

1. `git pull origin main` – Download and integrate the latest changes from the GitHub `main` branch into the local project.

## Important notes

- **Commit:** Saves a snapshot of your changes locally.
- **Push:** Uploads your committed changes to GitHub.
- **Pull:** Downloads and integrates changes from GitHub.
- **Status:** Shows the current state of your local repository.

**Remember:** Always check `git status` before pushing or pulling. Make sure your work is saved and resolve any conflicts before continuing.
