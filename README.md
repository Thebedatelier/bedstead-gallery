# The Bedstead Gallery

In-store bed frame catalogue for Emma Sleep Guildford. Static site served by GitHub Pages.

- `catalogue.json`: beds, sizes and fixed selling prices. Edit prices here (generated from the price sheet; no trade costs are kept in this repo).
- `stock.json`: which sizes are available. Refreshed every 2 hours by `.github/workflows/stock.yml` from The Bed Atelier's public product feed. Run it by hand from Actions > Refresh stock > Run workflow.
- `index.html`: the page. Order email and delivery fee are in `CONFIG` near the top of the script.
- `restock.json`: back-in-stock dates copied by hand from the Birlea portal, as `"SKU": {"due": "2027-01-20", "checked": "2026-12-30"}` inside `due`. Passed dates are not shown; sizes with no date say "Ask us for a date".
- `gone` in `stock.json` (set by the refresh) and `stock_birlea.json` (set by hand): sizes no longer sold. These stay hidden; other unavailable sizes show as out of stock.
