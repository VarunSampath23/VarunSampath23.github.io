# Maintaining the academic homepage

The three primary routes (home, publications, and news) use the lightweight
`academic` layout and `assets/css/academic.css`. They do not require the theme’s
JavaScript, publication badges, or a card-based layout. The remaining legacy
theme routes continue to exist.

## Add a news item

Create a new Markdown file in `_news/`:

```markdown
---
layout: post
date: YYYY-MM-DD 00:00:00 +0000
inline: true
related_posts: false
---

Our [paper title or acronym](/publications/#paper-bibtex-key) was accepted at **VENUE YEAR**.
```

Keep updates to one factual sentence when possible. Lead with the outcome,
highlight the venue or award, and link to the paper where available. Dates
are formatted automatically and items are sorted newest first. The homepage
news region scrolls; the archive displays every item in normal page flow.

## Add a publication

Add its BibTeX entry to `_bibliography/papers.bib`:

```bibtex
@inproceedings{uniqueKey,
  title = {Paper title},
  author = {Kumar, Varun Sampath and Coauthor, First Name},
  booktitle = {Full conference name},
  year = {2026},
  pdf = {https://example.org/paper.pdf},
  html = {https://example.org/paper},
  abstract = {Short, accurate abstract or abstract summary.},
  code = {https://github.com/VarunSampath23/repository},
  bibtex_show = {true},
  selected = {true}
}
```

- Use `selected={true}` only for the few papers you want to feature on Home.
  All entries appear on Publications regardless of selection.
- Use the exact author identity and venue, distinguish workshops from conferences,
  and keep official paper links current.
- If there is no verified paper-specific public repository, omit `code` to
  automatically show a link to your GitHub profile. Use `code_label={Repository}`
  if the linked repository has no public implementation yet.
- `abstract` is displayed only when readers expand it. Current entries contain
  concise summaries of the papers’ abstracts; replace them with the preferred
  author-approved wording when available.

## Replace the CV

Replace `assets/pdf/Varun_Resume_PhD.pdf` with the latest file. The site-level
`cv_pdf` setting in `_config.yml` is the single source used by navigation, the
homepage CV link, and the compatibility redirect at `/cv/`.

## Preview and deploy

The repository’s existing Jekyll GitHub Actions workflow builds pull requests;
merging into `main` triggers the normal GitHub Pages deployment. Do not edit the
generated `gh-pages` branch directly.
