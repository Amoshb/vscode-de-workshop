# DF Pagila Snippets

A tiny VS Code extension made for the Aviva Data Engineering cohort. It contains no code, only snippets.

| Prefix | Language | Inserts |
|---|---|---|
| `df-engine` | Python | `get_engine()`, which reads `.env` and connects to Pagila |
| `df-read-sql` | Python | A query on Pagila read into a pandas DataFrame |
| `df-main` | Python | `main()` and `if __name__ == "__main__":` |
| `pg-rentals` | SQL | Rentals joined to film and customer for a date range |
| `pg-revenue` | SQL | Total payments per month |

Type the prefix in a `.py` or `.sql` file and press Tab (or pick it from the suggestions). Press Tab again to jump between the highlighted fields.

## How it's built

`package.json` is the manifest: name, version, publisher, and a `contributes` section that points at the two snippet files. Packaging it makes a `.vsix` file:

    npx @vscode/vsce package

Install the `.vsix` from the Extensions view (`...` > Install from VSIX...) or from a terminal:

    code --install-extension df-pagila-snippets-0.1.0.vsix
