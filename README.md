# The Bedstead Gallery

In-store bed frame catalogue for Emma Sleep Guildford. Static site served by GitHub Pages.

- `catalogue.json`: beds, sizes and fixed selling prices. Edit prices here (generated from the price sheet; no trade costs are kept in this repo).
- `stock.json`: which sizes are available. Refreshed every 2 hours by `.github/workflows/stock.yml` from The Bed Atelier's public product feed. Run it by hand from Actions > Refresh stock > Run workflow.
- `index.html`: the page. Order email and delivery fee are in `CONFIG` near the top of the script.
