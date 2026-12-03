# Snippet: undo the last commit but keep the changes

```bash
git reset --soft HEAD~1
```

Changes go back to staged. Use `--mixed` to unstage them too. Never use `--hard` unless you want the changes gone.
