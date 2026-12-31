# Saved, Found

A small open-source tool to search your own saved posts by keyword, creator, or collection.

Instagram saved items are hard to search. Saved, Found starts from a simple idea: export or collect your own saved-post metadata into a JSON file, then search it instantly — privately, on your own machine.

> Privacy first: this project does not scrape Instagram, does not ask for passwords, and does not upload your data anywhere. It only searches a file you provide.

## Features

- Search by keyword in captions and titles
- Filter by creator
- Filter by collection
- Works offline with a local JSON file
- No account, no password, no tracking

## Quick start

```bash
python3 saved_found.py examples/sample_saved.json --query kashmir
python3 saved_found.py examples/sample_saved.json --creator koffeeluvrr
python3 saved_found.py examples/sample_saved.json --collection Travel
```

## Data format

```json
[
  {
    "title": "Winter in Kashmir",
    "caption": "Snowfall over Dal Lake",
    "creator": "koffeeluvrr",
    "collection": "Travel",
    "url": "https://www.instagram.com/p/example/"
  }
]
```

## Roadmap

- [ ] Import from a CSV export
- [ ] Simple local web UI
- [ ] Tag suggestions from captions
- [ ] Duplicate detection

## Contributing

Issues and pull requests are welcome. Please keep contributions privacy-first: no scraping, no credential handling, no uploading user data.

## Licence

MIT
