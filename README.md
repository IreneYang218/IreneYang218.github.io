# Xi (Irene) Yang’s website

This is a static Jekyll site for the existing GitHub Pages repository. The Warm Editorial design is in `assets/site.css`. The content and links are kept in separate files so most updates don’t require editing a template.

| To update | Edit |
| --- | --- |
| Homepage bio and social profiles | `_data/profile.yml` |
| Selected projects | `_data/work.yml` |
| Articles published elsewhere | `_data/writing.yml` |
| Earlier projects and publications | `_data/archive.yml` |
| A new article or learning note | `_posts/YYYY-MM-DD-short-title.md` |

The homepage features the first three projects in `_data/work.yml`. The Selected Work page at `/work/` shows the full list and any optional `impact_link` entries. Keep project IDs stable so links to individual projects keep working.

Use a unique file slug for each post. Jekyll adds Markdown posts to the writing list and publishes each under `/writing/short-title/`. Keep a published slug stable so shared links and citations keep working. This is an example front matter block, followed by your Markdown body:

```yaml
---
title: "Your article title"
description: "A short description for the writing index."
---
```

## Preview and check

Use Ruby 3.3 with Bundler and Python 3. Run these from the repository root:

```sh
bundle install
bundle exec jekyll serve
```

Open `http://127.0.0.1:4000/` for the homepage. To build and check all local page links, anchors, and assets:

```sh
bundle exec jekyll build --strict_front_matter
python3 scripts/check_site.py
```

The archive uses thumbnails from the original portfolio and keeps its original project links. Legacy homepage section links for `#ml`, `#nlp`, and `#ds` go to their corresponding archive sections. The local `pdf/` directory is ignored by Git and excluded from Jekyll output.

The profile marks are from [Bootstrap Icons](https://icons.getbootstrap.com/) under the [MIT license](assets/licenses/bootstrap-icons.txt).
