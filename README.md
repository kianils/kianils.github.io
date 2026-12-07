# kianils.github.io

Personal portfolio of Lyla Kiani — data engineer at IBM. Live at https://kianils.github.io.

Built with Jekyll (no theme) and deployed by GitHub Actions (`.github/workflows/pages.yml`).

## Edit content

| What | Where |
|------|-------|
| Data & software projects | `_projects/*.md` (front matter: `title`, `summary`, `category`, `order`, `stack`, `repo`) |
| Fabrication builds | `_portfolio/*.md` (front matter adds `image` for the card) |
| Experience | `_data/experience.yml` |
| Volunteering | `_includes/community.html` |
| Skills | `_includes/skills.html` |
| Résumé PDF | `assets/files/Lyla-Kiani-Resume.pdf` |
| Name, email, links, nav | `_config.yml` |
| Pixel art (scene, icons, leaves) | edit `tools/make_pixel_art.py`, then run `python3 tools/make_pixel_art.py` |
| Background music (original tune) | `assets/js/music.js` (`MELODY`, `CHORDS`, `BPM`) |

`order` controls position in the homepage carousels and index pages (lower comes first).

## Run locally

```bash
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000.
