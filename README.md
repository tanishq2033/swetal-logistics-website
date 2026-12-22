# Swetal Logistics website

## Run locally

Build the static pages and start a local preview:

```sh
python3 build.py
python3 -m http.server 8000 --directory public
```

Open <http://localhost:8000>.

## Publish

The GitHub Actions workflow builds the site and publishes it to GitHub Pages.
The source and generated pages are kept separate from the large video files.
Videos are linked from the `media-v1` GitHub Release so they do not exceed
GitHub's per-file limit for Git repositories.

The build generates canonical URLs, social-sharing metadata, Organization
structured data, `sitemap.xml`, and `robots.txt`. Set `SITE_URL` to the public
site root when deploying to a different domain.
