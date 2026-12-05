# thomasckng.github.io

Personal website, built with Jekyll from the [Academic Pages](https://github.com/academicpages/academicpages.github.io) template and deployed to GitHub Pages by `.github/workflows/jekyll.yml`.

## Content

- `_pages/`: the About, Publications and Software pages.
- `_data/navigation.yml`: the header tabs.
- `_config.yml`: name, sidebar links and analytics.

## Publications

The Publications page is built from INSPIRE. `scripts/fetch_inspire.py` writes `_data/inspire.json`; the deploy workflow runs it on every push to `main` and daily at 04:19 Amsterdam time, and commits the file when it changes.

- Lead-author and co-authored papers appear automatically.
- Collaboration papers appear only if their INSPIRE record number is listed in `_data/publications.yml`, which also holds the contribution notes.

## Local preview

```bash
python3 scripts/fetch_inspire.py   # optional: refresh the publication list
docker compose up -d --build
docker compose exec jekyll-site bash -c "bundle exec jekyll serve -H 0.0.0.0 --config _config.yml,_config_docker.yml"
```

Then open http://localhost:4000.
