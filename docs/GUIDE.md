# Build Your Own Academic Website: The Complete Guide

**A free personal website with a form-based editor and a CV that builds itself**

This guide explains how to build, run, and maintain a personal academic website like the one this starter kit came from. It assumes no web-development experience. If you follow Part 2 step by step, you'll have a live site in an afternoon. The other parts explain how everything works, so you can change it with confidence later.

---

## Contents

1. [What you get, and how it fits together](#1-what-you-get-and-how-it-fits-together)
2. [Setup from zero, step by step](#2-setup-from-zero-step-by-step)
3. [Map of the repository](#3-map-of-the-repository)
4. [Jekyll: configuration, data, pages, and menus](#4-jekyll-configuration-data-pages-and-menus)
5. [Pages CMS: the editing forms](#5-pages-cms-the-editing-forms)
6. [Publishing: GitHub Actions and GitHub Pages](#6-publishing-github-actions-and-github-pages)
7. [The CV system](#7-the-cv-system)
8. [The publications pipeline: DOIs, BibTeX, ORCID, Crossref, and OpenAlex](#8-the-publications-pipeline-dois-bibtex-orcid-crossref-and-openalex)
9. [Making it yours: look, sections, and old addresses](#9-making-it-yours-look-sections-and-old-addresses)
10. [Safety features built in](#10-safety-features-built-in)
11. [Working with an AI coding assistant](#11-working-with-an-ai-coding-assistant)
12. [Troubleshooting](#12-troubleshooting)
13. [Checklists](#13-checklists)
14. [Appendix: CV data field reference](#14-appendix-cv-data-field-reference)

---

## 1. What you get, and how it fits together

### The site

- **Home page:** your photo, titles (each linking to its unit), tagline, profile links, bio, current projects, hobbies, the latest blog posts, news, and awards.
- **Projects:** one page per project, with current and archived lists, photos, galleries, links, collaborators, and videos.
- **Publications:** every publication type in its own numbered list, with links (or DOI links), counts, and a **Download BibTeX** button.
- **Teaching & Resources:** courses you developed, courses taught (by title and by term), graduate students, teaching projects, and how-to videos.
- **Service & Leadership:** leadership roles and what came of them, plus every committee and review role, grouped the way you choose.
- **Making & Interests:** the non-academic side, with how-to videos.
- **Blog:** with an RSS feed, and an optional "Also published at" link for Medium or LinkedIn copies.
- **CV:** nine sections built from the same data as everything else, with an ORCID iD badge and QR code, a print layout, and a **Download PDF** button whose PDF is regenerated on every publish.
- **The basics:** fast loading, phone-first design, dark mode, accessibility (contrast, keyboard use, screen readers, skip link), a sitemap, social-sharing previews, and a search-engine "Person" card.

### What it costs

Nothing. GitHub Pages hosting, GitHub Actions builds, and the hosted Pages CMS free tier cover a personal site. A custom domain (optional) costs whatever your registrar charges.

### The four moving parts

```
You, in a browser: app.pagescms.org (web forms)
        │  Save
        ▼
GitHub: a commit on your repository's main branch
        │
        ▼
GitHub Actions: "Build and publish site"
   1. makes publications.bib from your data
   2. Jekyll turns Markdown + YAML into HTML pages
   3. headless Chrome prints /cv/ to files/cv.pdf
        │
        ▼
GitHub Pages: https://USERNAME.github.io (the world sees it)
```

1. **The repository** on GitHub holds everything: your words (Markdown files), your structured data (YAML files), photos, and the templates. It is the single source of truth.
2. **Jekyll** is a "static site generator." It reads the content and data and writes plain HTML pages. There's no database and no server code, so there's nothing to hack or patch.
3. **GitHub Actions** runs Jekyll for you every time something changes on the `main` branch, then hands the finished pages to **GitHub Pages**, which serves them.
4. **Pages CMS** is a free web app that reads a file called `.pages.yml` in your repository and turns it into friendly forms. When you press Save, it commits the change to GitHub, which triggers a rebuild. You never have to touch a file unless you want to.

### Why the CV is special

Most academic sites copy the CV by hand into several pages and drift out of date. Here, the CV lives as data in `_data/cv/*.yml` (one file per section). The CV page, the Publications page, the Teaching page, the Service page, the home page's news and awards, the BibTeX file, and the PDF are all *generated* from that one copy. Add a paper once, and it appears everywhere.

### Why not just fork someone's site?

You could, but a fork stays linked to the original: GitHub shows "forked from…" and a tempting **Sync fork** button that can overwrite your work, and you'd inherit someone else's data and history. This starter is a clean template with sample data only.

---

## 2. Setup from zero, step by step

Allow two to four hours, most of it spent on your own content.

### 2.0 Gather these first

- [ ] A GitHub account (free): <https://github.com/signup>. Your username becomes your site address: `https://USERNAME.github.io`. Choose it with that in mind (you can rename later, but links break).
- [ ] A square portrait photo, at least 800 × 800 pixels (JPG or PNG).
- [ ] Your CV as a Word file or PDF.
- [ ] A two- or three-paragraph bio.
- [ ] Your profile links: institutional directory page, Google Scholar, ORCID, LinkedIn, GitHub, and lab or center pages.
- [ ] Your ORCID iD, if you have one (it looks like `0000-0000-0000-0000`).
- [ ] Decide how your CV groups things (you can change this later; see 2.6):
  - career groups (for example Faculty, Administration, Industry),
  - funding periods (for example "Current institution" and "Previous institution", or "Post-tenure" and "Pre-tenure"),
  - teaching institutions,
  - service groups (for example University, College, Department, Community, Professional organizations, Reviewing).

### 2.1 Create your repository from the template

**If the starter is on GitHub as a template repository** (it shows a green **Use this template** button):

1. Sign in to GitHub and open the starter repository.
2. Click **Use this template → Create a new repository**.
3. **Owner:** you. **Repository name:** exactly `USERNAME.github.io`, with your username in place of `USERNAME`, all lower case. (This special name makes it your main site at `https://USERNAME.github.io`. See 2.9 if you want a different name.)
4. **Public.** (GitHub Pages is free for public repositories. Your data is public anyway once it's on a website.)
5. Leave "Include all branches" off. Click **Create repository**.

**If you received the starter as a folder or zip file:**

1. On GitHub, click **+ → New repository**. Name it `USERNAME.github.io`, make it **Public**, and don't add a README. Click **Create repository**.
2. On the new, empty repository's page, click **uploading an existing file**.
3. Drag in *everything inside* the starter folder (not the folder itself). Make sure the hidden items come too: `.github` (a folder), `.pages.yml`, and `.gitignore`. On a Mac, press **Cmd + Shift + .** in Finder to show hidden files; on Windows, turn on **View → Show → Hidden items** in File Explorer. Browser uploads sometimes skip folders that start with a dot. If `.github` doesn't appear in the repository afterwards, create its files by hand: **Add file → Create new file**, type `.github/workflows/pages.yml` as the name, and paste in the contents. Repeat for `check.yml`, `doi-metadata.yml`, and `.github/dependabot.yml`.
4. Commit directly to the `main` branch.

> **Tip:** If you are comfortable with Git, `git init`, commit, add the remote, and `git push -u origin main` is more reliable than the browser upload.

### 2.2 Turn on GitHub Pages (built by Actions)

1. In your repository, open **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**. (Not "Deploy from a branch.")
3. Open the **Actions** tab. If you see a failed "Build and publish site" run, that's expected: it ran before Pages was switched on. Click **Build and publish site** in the left list, then **Run workflow → Run workflow**.
4. Wait about two minutes for a green ✓. Your site is live at `https://USERNAME.github.io` with the sample content.

If the Actions tab says workflows are disabled, click the button to enable them.

### 2.3 Tell the site who you are (the one file you edit by hand)

1. In the repository, click `_config.yml`, then the pencil icon (Edit).
2. Change:
   - `title:` your name as you want it in browser tabs and search results.
   - `description:` one sentence (title, department, institution, and what you work on).
   - `url:` `https://USERNAME.github.io` (no slash at the end).
   - `timezone:` your time zone, for example `America/Chicago` or `Europe/London`.
3. Click **Commit changes**. The site rebuilds in about two minutes.

Everything else is done through forms.

### 2.4 Connect Pages CMS

1. Go to <https://app.pagescms.org> and click **Sign in with GitHub**. Approve the sign-in.
2. When asked, **install the Pages CMS GitHub App** on your account. You can give it access to *only* your `USERNAME.github.io` repository (recommended) rather than all repositories.
3. Back in Pages CMS, search for your repository and open it. The left sidebar lists the forms defined in `.pages.yml`: **Blog posts**, **Projects & Interests**, **How-to videos**, **Home page text**, **Section pages**, **Settings**, the **Add ·** forms, and the **CV ·** forms.

To let a staff member or student help, invite them from Pages CMS (they see forms, not files), or add them as a collaborator on the GitHub repository.

### 2.5 Fill in Settings and the home page

1. **Settings:** your full name, short name (top left of every page), title line, the titles beside your photo (each links to its unit), tagline, email, ORCID iD, and links. Upload your photo with the photo field (it goes to `photos/site/`). Save.
2. **Home page text:** your bio. Save.
3. **Section pages:** rewrite each page's intro line. Uncheck *Show in the menu* for any section you don't want yet (for example the Blog, until you have a post).
4. Wait two minutes and reload your site.

> **ORCID QR code (optional):** ORCID can show a QR code for your iD on your ORCID record page. Save it as a PNG, upload it in Settings → *ORCID QR code*, and it appears at the top right of the CV on wide screens and in print.

### 2.6 Set up your CV groupings (one-time, by hand)

The CV, Teaching, and Service pages group items into headings you choose. Those headings live in **`_data/cv_config.yml`**, and because Pages CMS can't read that file, the same values also appear as drop-downs in **`.pages.yml`**. You must change both.

1. Open `_data/cv_config.yml` on GitHub and edit:
   - `position_groups` (CV section 1),
   - `grant_periods` (CV section 4),
   - `institutions` (CV section 6 and the Teaching page),
   - `service_scopes` (CV section 8 and the Service page). Each has a `name`; optionally an `anchor` and `jump` (adds a jump link at the top of the Service page), and `summary: true` for one group shown first under its own heading.
2. Open `.pages.yml` and search for `keep in step with _data/cv_config.yml`. Each marked list must contain exactly the same values, spelled exactly the same way (the dash in "Institution – College" is an en dash, `–`, not a hyphen). There are two copies of the service list (the **Add · Service role** form and the **CV · 8. Service** form), two of the grant periods, three of the institutions, and one of the position groups.
3. Commit both files.

If a value saved in an item doesn't match any heading, that item silently doesn't show. This is the most common "where did my entry go?" problem (see Troubleshooting).

### 2.7 Load your CV

You have three options. Option B is the fastest for most people.

**A. Type it into the forms.** Open each **CV ·** form in Pages CMS and replace the sample items with yours. Fine for a short CV; slow for 100+ publications.

**B. Have an AI assistant convert it.** Give a capable AI assistant (one that can read your CV file) the prompt in section 11.3, along with this guide's field reference (section 14). It writes the ten YAML files. Paste each one over the matching file in `_data/cv/` on GitHub (open the file, pencil icon, select all, paste, commit). Then check the CV page carefully against your original: AI conversion is good but not perfect, especially with links, years, and author lists.

**C. Write a conversion script.** If your CV is very regular, a script can turn a Markdown or HTML export of it into YAML. Write to an empty scratch folder and compare before you replace the live files.

Whichever you choose: keep your old Word CV until you've checked the generated PDF (section 7.5) and are happy with it.

### 2.8 Replace the sample content

- **Projects & Interests:** delete the four sample entries and add your own. *Where it shows* picks the page: research → Projects, teaching → Teaching & Resources, leadership → Service & Leadership, interests → Making & Interests.
- **Blog posts:** delete or rewrite the welcome post.
- **How-to videos:** optional.

### 2.9 Optional: a different repository name or a custom domain

- **Project site:** if you name the repository something else (say `website`), the site lives at `https://USERNAME.github.io/website/`. Set `baseurl: "/website"` in `_config.yml`. Templates handle this automatically, but photos inserted *inside* rich-text write-ups by Pages CMS use paths like `/photos/...`, which will break under a base URL. A `USERNAME.github.io` repository avoids that.
- **Custom domain:** buy a domain, then follow GitHub's guide: Settings → Pages → Custom domain (<https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site>). Then set `url:` in `_config.yml` to the new address. Tick **Enforce HTTPS** once it's available.

### 2.10 Protect your work (five minutes, recommended)

1. **Settings → Rules → Rulesets → New branch ruleset:** target the default branch; enable **Restrict deletions** and **Block force pushes**. (Don't require pull requests, or Pages CMS saves will be blocked.)
2. **Settings → Code security** (wording varies): turn on **Dependabot alerts**, **Secret scanning**, and **Push protection**.
3. Dependabot is already configured (`.github/dependabot.yml`) to open a monthly pull request when one of the GitHub Actions the workflows use has an update. Review and merge those when the check build is green.

You're live. Bookmark `app.pagescms.org`.

---

## 3. Map of the repository

| Path | What it is | Who edits it |
|---|---|---|
| `_config.yml` | Site wiring: title, address, plugins, collections, defaults | You, once (2.3) |
| `.pages.yml` | Defines every Pages CMS form | Only when adding a new kind of content |
| `index.md` | Home page bio | Pages CMS: Home page text |
| `pages/*.md` | One file per section page: title, menu position, intro line, which template | Pages CMS: Section pages |
| `_posts/YYYY-MM-DD-title.md` | Blog posts | Pages CMS: Blog posts |
| `_projects/*.md` | Projects, courses, leadership roles, and hobbies | Pages CMS: Projects & Interests |
| `_data/settings.yml` | Name, titles, photo, contact, ORCID, links | Pages CMS: Settings |
| `_data/cv_config.yml` | Your CV's headings and their order | You, by hand (2.6) |
| `_data/cv/*.yml` | The CV, one file per section (the master copy) | Pages CMS: CV · forms |
| `_data/cv/orcid_types.yml` | Default ORCID work type for each publication type | Rarely |
| `_data/cv_new/*.yml` | Short "just added" lists from the Add · forms | Pages CMS: Add · forms; emptied by `_tools/fold_in.py` |
| `_data/howtos.yml` | Standalone how-to videos | Pages CMS: How-to videos |
| `_layouts/*.html` | Page templates (one per page type) | Rarely (design changes) |
| `_includes/*.html` | Reusable template pieces: lists, cards, link checkers | Rarely |
| `assets/css/site.css` | The one stylesheet; colors and fonts at the top | For a new look (section 9) |
| `assets/js/site.js` | Small script: phone menu, click-to-load videos, print button, folding long lists | Rarely |
| `assets/favicon.svg` | Browser tab icon (your initials) | Once |
| `assets/img/orcid-id.svg` | ORCID's iD icon | Never |
| `photos/` | Uploaded images (`site/`, `projects/`, `blog/`, `interests/`) | Pages CMS uploads |
| `files/` | Uploaded PDFs and downloads | Pages CMS uploads |
| `_tools/make_bib.py` | Builds `/publications.bib` from the data (runs on every publish) | Never |
| `_tools/make_cv_pdf.sh` | Prints `/cv/` to `files/cv.pdf` (runs on every publish) | Never |
| `_tools/doi_metadata.py` | Fetches Crossref details for DOIs (run on demand) | Never |
| `_tools/fold_in.py` | Moves Add · items into the main CV lists | Run occasionally |
| `.github/workflows/pages.yml` | Build and publish on every change to `main` | Never |
| `.github/workflows/check.yml` | Test-build every other branch and pull request (never publishes) | Never |
| `.github/workflows/doi-metadata.yml` | On-demand Crossref fetch | Never |
| `.github/dependabot.yml` | Monthly update checks for the workflows | Never |
| `_layouts/redirect.html` | Template for sending old addresses to new pages | When moving from an old site |
| `404.html` | "Page not found" page | Rarely |
| `README.md` | Everyday cheat sheet | Optional |
| `docs/GUIDE.md` | This guide (not published on the site) | Optional |

Folders starting with `_` are Jekyll's special folders: they are inputs, not pages. `_site/` (ignored by Git) is where a local build writes its output.

---

## 4. Jekyll: configuration, data, pages, and menus

### 4.1 The essentials

Jekyll reads:
- **Markdown files with "front matter"**: a block of settings between two `---` lines at the top, followed by text. For example, a project:

  ```yaml
  ---
  title: Sample Research Project
  area: research          # which page lists it
  status: current         # current or archived
  years: 2024–present
  order: 10               # lower numbers come first
  summary: One sentence for the card.
  ---
  The write-up, in Markdown.
  ```
- **Data files** in `_data/` (YAML), available in templates as `site.data.<filename>`.
- **Templates** in `_layouts/` and `_includes/`, written in HTML plus **Liquid**, a simple template language: `{{ value }}` prints something; `{% for … %}`, `{% if … %}` add logic.

GitHub's build uses the `github-pages` package (Jekyll 3.10 and Liquid 4 at the time of writing), with only the plugins it allows. This site uses two: `jekyll-sitemap` and `jekyll-feed`.

### 4.2 `_config.yml` in detail

- `collections: projects:` makes `_projects/` a collection with one page each at `/projects/<file-name>/`.
- `permalink: /blog/:year/:month/:title/` sets blog post addresses.
- `defaults:` gives every file in `pages/` the `page` layout and the address `/<file-name>/`; every post the `post` layout; and every project the `project` layout, `status: current`, and `area: research` unless it says otherwise.
- `exclude:` keeps `README.md`, `docs/`, `_tools/`, and similar out of the published site.

### 4.3 Pages and the menu

Each file in `pages/` is a section page. Its front matter decides everything:

```yaml
---
title: Teaching & Resources
layout: teaching      # which template in _layouts/ builds the page
menu: true            # show in the top menu?
menu_order: 30        # menu position, low to high
intro: "The line under the title."
---
```

The header (`_includes/header.html`) builds the menu from every page with `menu: true`, sorted by `menu_order`. It also highlights the right menu item on project and blog pages.

**Add a plain page** (for example "Contact"): create `pages/contact.md` with `title`, `layout: page`, `menu: true`, a `menu_order`, an `intro`, and Markdown text below. It appears in the Section pages form automatically.

### 4.4 How the list pages decide what to show

- **Projects page** (`_layouts/projects.html`): every project whose `area` isn't `interests`, split into current (sorted by `order`) and archived (sorted by `years`, newest first).
- **Teaching, Service, and Making & Interests** add projects with `area` teaching, leadership, or interests respectively.
- **Home** shows up to six current work projects, four current interests, three posts, six news items, and six awards.

### 4.5 Long lists fold

Any list marked `data-preview="5"` in a template shows its first five items and a **Show all N** button (lists only three or fewer items longer stay open). The CV and Publications pages have **Expand all**. Without JavaScript, and when printing, everything shows.

### 4.6 Previewing on your own computer (optional)

You don't need this: the check build (section 6.2) tests every branch on GitHub. But if you want instant previews:

1. Install Ruby (<https://www.ruby-lang.org/en/documentation/installation/>).
2. Run `gem install github-pages` (installs the same Jekyll and plugins GitHub uses).
3. In the repository folder, run `jekyll serve` and open <http://localhost:4000>.

The BibTeX file and CV PDF are only made by the GitHub workflow. To make them locally, see section 7.5 and 8.3.

---

## 5. Pages CMS: the editing forms

Docs: <https://pagescms.org/docs>. Configuration reference: <https://pagescms.org/docs/configuration/>.

### 5.1 How `.pages.yml` is organized

```yaml
settings:
  commit:
    identity: user        # commits are attributed to the person editing

media:                    # where uploads go
  - name: photos
    input: photos         # folder in the repository
    output: /photos       # address on the site
    extensions: [jpg, jpeg, png, gif, webp]   # no SVG: it can carry scripts
  - name: files
    input: files
    output: /files

content:                  # one entry per form in the sidebar
  - name: posts
    label: Blog posts
    type: collection      # a folder of files, one per entry
    path: _posts
    filename: "{fields.date}-{primary}.md"
    fields: [...]
  - name: settings
    label: Settings
    type: file            # a single file
    path: _data/settings.yml
    format: yaml
    fields: [...]
```

Two kinds of form:
- **`type: collection`** edits a folder: one Markdown file per entry, with front matter fields and a `body` (the rich-text box). Used for posts, projects, and section pages.
- **`type: file`** edits one file. With `list: true`, the whole file is a list of items (used for every CV file and the Add files).

Field types used here: `string` (one line), `text` (several lines), `rich-text` with `format: markdown` (the editor with a toolbar), `date`, `number`, `boolean` (a checkbox), `select` (a drop-down; `options.values` lists choices, each a plain value or `{ value, label }`), `image` and `file` (with `options.media` and `options.path` to pick the upload folder; `multiple: true` for galleries), and `object` (a group of sub-fields; with `list: true`, a repeatable group, such as links or videos). `hidden: true` keeps a field out of the form but still writes its default (used for `layout`). `required: true` stops a save until it's filled in.

### 5.2 The "Add ·" pattern, and why it exists

In a `type: file` list, Pages CMS puts the **Add** button at the bottom and shows every item open. With 100+ publications, that's a long scroll on a phone, and these whole-file lists can't be collapsed. So each long CV list has a companion **Add ·** form that saves to a tiny file in `_data/cv_new/`:

| Add form | Saves to | Shows in |
|---|---|---|
| Add · Publication, talk, or game | `_data/cv_new/publications.yml` | Publications page, CV 5 |
| Add · Press or news item | `_data/cv_new/press.yml` | Publications page, CV 5, home page news |
| Add · Service role | `_data/cv_new/service.yml` | Service page, CV 8 |
| Add · Grant | `_data/cv_new/grants.yml` | CV 4 |
| Add · Graduate student | `_data/cv_new/theses.yml` | Teaching page, CV 7 |

`_includes/cv-new.html` merges them with the master lists, so new items appear immediately, **above** the numbered entries (the last-added item first), and the counts include them. Now and then, `_tools/fold_in.py` moves them into the master lists with proper numbers (section 7.4).

### 5.3 Adding a field to a form

Example: add a "Video" link to awards.

1. In `.pages.yml`, find `cv_awards` and add `- { name: video, label: "Video link (https://…)", type: string }` to its fields.
2. In the template that prints awards (`_layouts/cv.html`, section 9, and `_layouts/home.html`), print it, using the link checker: `{% include safe-url.html url=a.video %}{% if safe_url != "" %} <a href="{{ safe_url | escape }}">Video</a>{% endif %}`.
3. Commit on a branch, wait for the green check build, and merge.

Pages CMS reads `.pages.yml` fresh, so the new box appears on the next page load.

### 5.4 Adding a whole new kind of content

Example: a "Talks" collection with its own page.

1. Add `talks: { output: true, permalink: /talks/:name/ }` under `collections:` in `_config.yml`, and a default giving `type: talks` a layout.
2. Create `_talks/` with one sample file.
3. Add a `type: collection` entry to `.pages.yml` pointing at `_talks`.
4. Create a layout for one talk and a list layout, plus `pages/talks.md` that uses the list layout.

An AI coding assistant can do all four from a one-paragraph description (section 11).

### 5.5 Pages CMS gotchas

- **Drop-down values must match `cv_config.yml` exactly** (section 2.6).
- **Years can be saved as numbers or text.** If you type `2026` in one item and `'2026'` sits in another, Jekyll's `sort` can fail with "comparison of Array with Array failed" and stop the whole build. The templates avoid sorting on fields like that where possible, and `fold_in.py` stores years as text. If you write a new template, don't `sort` on a field editors type freely, or use `sort: "field", "last"` only on fields you control.
- **A colon in a one-line summary** can break YAML (for example `summary: Art: paintings`). Pages CMS normally quotes it; if you edit files by hand, put quotes around any value with a colon.
- **Rich-text images** use `/photos/...` paths, which break under a `baseurl` (section 2.9).
- **Deleting is real.** Pages CMS commits deletions. Undo from GitHub: open the commit in the repository's history, and use **Revert**, or copy the old file back.

---

## 6. Publishing: GitHub Actions and GitHub Pages

### 6.1 "Build and publish site" (`.github/workflows/pages.yml`)

Runs on every push to `main` (every Pages CMS save is one) and on demand (**Actions → Build and publish site → Run workflow**).

**Build job** (read-only permissions):
1. Checks out the repository.
2. Installs PyYAML and runs `_tools/make_bib.py` → `publications.bib`. `continue-on-error`: a BibTeX problem never blocks a publish.
3. `actions/configure-pages`, then `actions/jekyll-build-pages` builds the site into `_site/`.
4. Runs `_tools/make_cv_pdf.sh _site` → `_site/files/cv.pdf`. Also `continue-on-error`.
5. Uploads `_site` as the Pages artifact.

**Deploy job** (the only job allowed to publish): `actions/deploy-pages`.

Design choices worth keeping:
- **Least privilege:** the build can only read; only the deploy job has `pages: write` and `id-token: write`.
- **Actions pinned to commit SHAs** (the long hex strings with a `# v7.0.1` comment), so a compromised tag can't change what runs. Dependabot proposes updates monthly.
- **`concurrency: pages`** stops two publishes from overlapping.
- **`if: !github.event.repository.is_template`** skips the build in the starter template repository itself (which has no site). A repository made from the template isn't a template, so it builds normally. If you ever mark your own site repository as a template, remove that line.
- **Cache-busting:** the stylesheet and script links end in `?v=<build time>`, so visitors get fresh CSS after each publish.

### 6.2 "Check site builds" (`.github/workflows/check.yml`)

Runs the same build on every branch except `main` and on pull requests, but never publishes. Make structural changes on a branch, wait for its green ✓, then merge. That way a broken template never reaches the live site.

### 6.3 Seeing what happened

**Actions** tab → click a run → click **build** → expand a step. Useful lines:
- `CV PDF: wrote _site/files/cv.pdf (N pages, N bytes)` or `CV PDF: …; keeping the existing …` (and why).
- `N entries -> publications.bib`.
- Jekyll errors name the file and line.

### 6.4 The live site looks old

GitHub's servers cache pages for a few minutes. Add `?v=anything` to the address (for example `https://you.github.io/cv/?v=2`) to skip the cache, or wait ten minutes.

### 6.5 Rolling back

Every change is a commit. To undo one: open the repository's commit history, open the bad commit, and use **Revert** (via a pull request), or ask an AI assistant to revert it on a branch. The site republishes automatically.

---

## 7. The CV system

### 7.1 The idea

The files in `_data/cv/` **are** your CV. Everything else is generated:

```
_data/cv/*.yml + _data/cv_new/*.yml
  + _data/settings.yml + _data/cv_config.yml
        │
        ├──▶ /cv/              (nine sections, print layout)
        │       └──▶ files/cv.pdf   (headless Chrome, every publish)
        ├──▶ /publications/    (publications + press)
        ├──▶ /teaching/        (teaching + theses)
        ├──▶ /service/         (administration + service)
        ├──▶ home page         (news + awards)
        └──▶ /publications.bib (BibTeX, every publish) ──▶ ORCID import
```

### 7.2 The ten files

| File | CV section | Shape |
|---|---|---|
| `positions.yml` | 1. Career history | list; grouped by `group` |
| `education.yml` | 2. Education | list |
| `administration.yml` | 3. Administrative accomplishments | list of roles, each with `highlights` |
| `funding.yml` | 4. Funding | `legend`, `summary` table, `grants` list grouped by `period` |
| `publications.yml` | 5.1–5.8 | list; grouped by `type`, numbered within type |
| `press.yml` | 5.9–5.10 | list; `kind` is `popular_press` or `news` |
| `teaching.yml` | 6. Teaching | `terminology_notes`, `terminology`, `course_development`, `courses_taught`, `courses_by_term` |
| `theses.yml` | 7. Graduate students | list |
| `service.yml` | 8. Service | list; grouped by `scope` |
| `awards.yml` | 9. Awards | list; sorted by `year`, newest first |

Field-by-field details are in section 14.

### 7.3 Numbering

Publications and press items carry a `number` **within their type** (journal 1, 2, 3…; conference 1, 2, 3…), highest = newest, as in many academic CVs. The lists print newest first using those numbers. Items with no number print first. If you don't want numbers, leave them blank everywhere; the lists still work (the numbers just don't show).

### 7.4 Adding items, and folding them in

Day to day, use the **Add ·** forms (section 5.2). When a few items have piled up:

```bash
git switch -c fold-in
python3 _tools/fold_in.py            # preview: lists what would move
python3 _tools/fold_in.py --write    # does it
git commit -am "Fold in new CV items" && git push -u origin fold-in
```

Then open a pull request, check the green build and the Publications and CV pages, and merge. The script numbers publications and press (highest in its type + 1, in the order added), puts new service rows, students, and grants at the top of their lists, stores years as text, and empties each Add file back to `[]` with its comment. It does **not** recalculate the funding summary table: update those totals in **CV · 4. Funding**. For publications, consider also filling in `title`, `authors`, `venue`, and `doi` for the export (section 8).

If you'd rather not use a terminal, ask an AI coding assistant: "Run `_tools/fold_in.py --write` on a branch and open a pull request."

### 7.5 The PDF

`_tools/make_cv_pdf.sh`, run after the Jekyll build:
1. Serves the built site on `localhost`.
2. Has headless Chrome print `/cv/` using the page's own print stylesheet (every folded list open, no buttons, no menu, black on white, headings kept with their content).
3. Checks the result: at least `CV_PDF_MIN_BYTES` (default 20,000) and `CV_PDF_MIN_PAGES` (default 1). Once your CV is full length, raise these (for example 100,000 bytes and 10 pages) by adding `env:` to that step in both workflows, so a half-rendered page can never replace a good PDF.
4. Copies it to `_site/files/cv.pdf`, the address in Settings → `cv_pdf`.

If anything fails, the script keeps whatever `files/cv.pdf` is committed in the repository (upload one in **Settings → CV PDF fallback**; your Word export is a good fallback), logs why, and the publish still succeeds.

**Run it yourself:** with Jekyll and Chrome installed, `jekyll build && bash _tools/make_cv_pdf.sh _site`, then open `_site/files/cv.pdf`. "Print this page" on the CV page in any browser gives the same layout.

**Changing the PDF's look:** edit the `@media print` rules at the bottom of `assets/css/site.css`. To rename the file, set `CV_PDF_NAME` for that step and change `cv_pdf` in Settings to match.

### 7.6 Why keep this as the master copy

Once the generated PDF looks right to you, retire the Word CV: one copy, always current, in version control, with every change dated. Annual reviews, promotion files, and grant biosketches can all be produced from the same YAML (an AI assistant can filter it by year or reformat it on request).

---

## 8. The publications pipeline: DOIs, BibTeX, ORCID, Crossref, and OpenAlex

### 8.1 Publication types and ORCID types

`type` is one of eight keys, each with its own list and heading:

| `type` | Heading | Default ORCID type (`orcid_types.yml`) | BibTeX type |
|---|---|---|---|
| `book_or_chapter` | Books and chapters | book-chapter | incollection |
| `journal` | Journal papers | journal-article | article |
| `game_or_simulation` | Shipped and published games and simulations | software | misc |
| `creative_work` | Additional creative works | artistic-performance | misc |
| `conference_paper` | Conference papers and extended abstracts | conference-paper | inproceedings |
| `peer_reviewed_abstract_or_talk` | Peer-reviewed abstracts, talks, panels, posters, workshops | conference-presentation | misc |
| `invited_talk` | Invited abstracts, talks, panels, posters, workshops | lecture-speech | misc |
| `sponsor_reviewed_report` | Sponsor-reviewed articles and technical reports | report | techreport |

An item's own `orcid_type` overrides the default (for example `book` for a whole book). To rename headings, edit the `label` text in the `pub-list.html` calls in `_layouts/publications.html` and `_layouts/cv.html`. To add or remove a type, change those calls, the select lists in `.pages.yml`, and `orcid_types.yml`.

### 8.2 Two layers of each entry

- **What the site shows:** `citation` (the full formatted citation, exactly as you want it), `year`, and `link`. If there's no `link` but there is a `doi`, the Link points to `https://doi.org/<doi>`.
- **What the export uses:** `title`, `authors` (`Family, G. I.; Family, G.`), `venue`, `doi`, and `orcid_type`. If `title` is missing, the export uses the citation as the title and adds a comment.

### 8.3 BibTeX export

On every publish, `_tools/make_bib.py` writes `/publications.bib` (the **Download BibTeX** button on the Publications page), including Add · items. Keys look like `<prefix>-journal-12` (prefix from Settings → *BibTeX key prefix*); unnumbered items get `<prefix>-journal-new-2026-a1b2c3`.

Make a subset (for a one-time ORCID import of just what ORCID is missing):

```bash
python3 _tools/make_bib.py _data/cv/publications.yml _data/cv/orcid_types.yml out.bib --only keys.txt
```

where `keys.txt` lists one key per line.

### 8.4 Getting your work onto ORCID

ORCID can't be written to without institutional Member API credentials, so the routes are:
1. **Crossref and DataCite auto-update:** in your ORCID record, grant them permission (ORCID → Account settings → Trusted parties; or accept the prompt the first time a publisher pushes a work). From then on, anything published with a DOI *and your ORCID iD in the submission* is added automatically. Always give your iD when you submit.
2. **Search & link / Add DOI:** in ORCID, **Works → Add → Search & link** or **Add DOI**.
3. **BibTeX import:** **Works → Add → Add BibTeX**, and choose `publications.bib` (or a subset). Keep files under about 50 entries; larger imports tend to fail. ORCID picks the work type from the BibTeX entry type (article → journal article, inproceedings → conference paper, incollection → book chapter, book → book, techreport → report, misc → other). Talks, games, and creative works arrive as "Other"; you can retype them in ORCID afterwards.

ORCID rules to know: you can edit only works you added yourself; works added by Crossref or Scopus can only be hidden, deleted, or out-ranked. Works sharing a DOI are grouped together. So: let auto-update handle DOI works, import BibTeX for the rest, and don't delete a DOI copy without making sure another DOI copy exists.

Show your iD on the site: Settings → *ORCID iD* adds the official iD badge and full URL under the CV title (ORCID's display guidelines), the iD icon on the ORCID link, and the optional QR code.

### 8.5 Crossref metadata for DOIs

**Actions → Fetch DOI metadata → Run workflow** runs `_tools/doi_metadata.py`, which asks Crossref for every DOI in your data and saves title, authors, venue, year, volume, issue, pages, publisher, and type to `_tools/doi_metadata.json`. It never edits your data: you (or an AI assistant) review the JSON and copy what you want into `publications.yml`. Run on a branch, it commits the JSON there for you; on `main`, it only prints a summary.

Crossref asks automated tools to identify themselves. Add a repository variable **`CROSSREF_MAILTO`** with your email (Settings → Secrets and variables → Actions → **Variables** → New repository variable). It's optional but polite and gets more reliable service.

You can also list works carrying your ORCID iD at `https://api.crossref.org/works?filter=orcid:0000-0000-0000-0000` (your iD in place of the zeros).

### 8.6 OpenAlex (optional)

OpenAlex (<https://openalex.org>) is a free index of scholarly works. Find your author ID by searching your name at openalex.org (it looks like `A5000000000`), and store each work's ID in `openalex_id` if you like. Since February 2026 the API requires a free key (created at openalex.org/settings/api), with a generous free daily allowance. Store the key as a repository **secret** (`OPENALEX_API_KEY`), never in a file.

### 8.7 Google Scholar

Google Scholar has no official API. Use it as a manual cross-check: compare your Scholar profile with your Publications page once or twice a year.

### 8.8 A weekly "new publications" job (optional design)

If you want new work discovered for you: a scheduled GitHub Action (weekly) queries OpenAlex (your author ID, with the API key) and Crossref (`filter=orcid:`), finds DOIs not yet in `publications.yml`, and opens **one pull request** with proposed YAML entries (citation, title, authors, venue, DOI, year) for you to review. Keep an ignore list for works you've rejected. Never let it merge on its own. An AI coding assistant can build this from that description, reusing `_tools/doi_metadata.py`.

### 8.9 How a new paper flows, end to end

1. You submit with your ORCID iD. On publication, Crossref adds it to ORCID.
2. In Pages CMS, **Add · Publication**: type, year, citation, DOI. It's on the site, CV, PDF, and BibTeX within minutes.
3. Later, fold it in (7.4) and fill in title, authors, and venue (Fetch DOI metadata helps).
4. If ORCID didn't get it automatically, import its BibTeX entry.

---

## 9. Making it yours: look, sections, and old addresses

### 9.1 Colors and fonts

All colors are CSS variables at the top of `assets/css/site.css`, with a second set for dark mode. Change `--accent` (links, buttons) and `--bg` (page background) first. Keep text contrast at least 4.5:1 (check at <https://webaim.org/resources/contrastchecker/>). Fonts are Source Serif 4 and Source Sans 3 from Google Fonts, loaded in `_layouts/default.html`; change `--f-serif` and `--f-sans` and the `fonts.googleapis.com` link together. If you'd rather not load anything from Google, delete those three `<link>` lines; the fallback fonts (Georgia, Helvetica, Arial) look fine.

### 9.2 Favicon

`assets/favicon.svg` is a teal square with initials. Edit the two letters (and the color) in the file.

### 9.3 Renaming, hiding, or removing sections

- **Rename a page:** Section pages → change *Page title*. The address stays the same.
- **Hide a page:** Section pages → uncheck *Show in the menu*. The page still exists at its address.
- **Remove the blog:** hide it, and delete the "From the blog" block from `_layouts/home.html`.
- **Rename the project areas** (research, teaching, leadership, interests): the values are in `.pages.yml` (*Where it shows*), and the logic is in `_layouts/project.html` (breadcrumbs), `_includes/header.html` (menu highlight), and the list layouts. Change the labels freely; change the values only together, everywhere.
- **Remove a CV section** (for example Funding): delete its block and jump link in `_layouts/cv.html` and its form in `.pages.yml`. Renumber the headings if you like.

### 9.4 Redirects from an old site

If people have links to your old site's pages, add one small file per old address in a `redirects/` folder:

```yaml
---
layout: redirect
permalink: /talks/            # the old address
redirect_to: /publications/#invited
sitemap: false
---
```

Visitors are forwarded, and search engines are told the new address. (This works only when the new site is on the same address as the old one.)

### 9.5 Moving from an existing GitHub Pages site

Keep the old site on a branch (for example `legacy`) before replacing it. To roll back: Settings → Pages → Source **Deploy from a branch**, branch `legacy`, folder `/ (root)`.

---

## 10. Safety features built in

Anything typed into a form is treated as untrusted:
- **Text is escaped** wherever a template prints it (`| escape`), so typed HTML shows as text. Write-ups, the bio, and blog posts are Markdown on purpose and aren't escaped (they're yours).
- **Links** become links only if they start with `https://` or `http://` (`_includes/safe-url.html`); `javascript:` and other tricks are dropped.
- **Images** must be a path on the site (`/photos/...`) or an `https://` address (`_includes/safe-img.html`).
- **Emails** must look like an address before they go into a `mailto:` link (`_includes/safe-email.html`).
- **Videos** need YouTube's 11-character ID (`_includes/video.html`), and YouTube's player loads only when someone clicks play (using the privacy-enhanced `youtube-nocookie.com` domain).
- **No SVG uploads**, because an SVG can contain script.
- **Workflows** use least-privilege permissions and pinned Actions (section 6.1).

Keep these patterns when you add templates: always pass typed links through `safe-url.html` and typed images through `safe-img.html`, and print text with `| escape`.

---

## 11. Working with an AI coding assistant

An AI coding assistant (Claude Code, GitHub Copilot, Cursor, Codex, or similar) with access to your repository can make structural changes, import data, and fold in items. The workflow that keeps the live site safe:

### 11.1 The safe workflow

1. **Branch** from the latest `main`.
2. Make the change and **push the branch**. The check build tests it on GitHub.
3. **Open a pull request** with a plain-English summary and, for visual changes, before-and-after screenshots.
4. **You** review and merge (or say "go ahead" and let the assistant merge). Never let an assistant force-push to `main`.
5. After the publish, check the live page with `?v=<anything>` to skip the cache.

Only one assistant (or person) should work on structural changes at a time; parallel branches fall behind `main` and conflict. Pages CMS edits in between are fine: merge `main` into the branch before merging.

### 11.2 Prompts that work

- *Add a field:* "In this Jekyll + Pages CMS site, add an optional 'Video link' field to awards: in `.pages.yml` and printed on the CV and home page through `safe-url.html`. Work on a branch, wait for the check build, and open a pull request."
- *Fold in:* "Run `python3 _tools/fold_in.py --write` on a branch, fill in title, authors, and venue for any new publications that have a DOI (use Crossref), and open a pull request."
- *Restyle:* "Change the accent color to a dark navy that passes WCAG AA contrast in light and dark mode. Show me before-and-after screenshots."
- *New section:* "Add a 'Talks' collection with its own page and a Pages CMS form, following how `_projects` works."

### 11.3 Prompt: convert your CV into the site's data

> I'm attaching my CV. Convert it into the YAML data files for my Jekyll website. Produce these files, following the field lists in the attached guide (section 14) exactly: `positions.yml`, `education.yml`, `administration.yml`, `funding.yml`, `publications.yml`, `press.yml`, `teaching.yml`, `theses.yml`, `service.yml`, and `awards.yml`. Rules: use only these grouping values (paste your `cv_config.yml` here); quote every year as text (`'2024'`); keep each citation exactly as written in the CV; number publications within each type with the highest number for the newest; put every URL you find in `link` or `url` with `https://` in front; split each publication's authors as `Family, G. I.; Family, G.`; and leave a field as `''` rather than guessing. Then list anything you weren't sure about.

Check the result line by line against your CV before replacing the sample files.

---

## 12. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Site shows a 404 right after setup | Pages source isn't GitHub Actions, or no successful publish yet | Settings → Pages → Source: **GitHub Actions**; then Actions → Build and publish site → Run workflow |
| "Build and publish site" fails at deploy with "Pages not enabled" / "Get Pages site failed" | Pages was turned on after the first run | Re-run the workflow (2.2) |
| A save in Pages CMS doesn't appear on the site | Build still running, failed, or cache | Wait 2–5 minutes; check Actions for a red ✗; add `?v=2` to the address |
| Red ✗ with "YAML Exception … mapping values are not allowed" | A colon or quote in a hand-edited value | The error names the file and line; put the value in quotes |
| Red ✗ with "comparison of Array with Array failed" | A template sorts a field saved as a number in some items and text in others | Make the values consistent (quote years), or remove that `sort` |
| A new service item, grant, course, or job doesn't show | Its group value doesn't match `cv_config.yml` | Make the drop-down values in `.pages.yml` match `cv_config.yml` exactly (en dash `–` vs hyphen `-` matters) |
| A link shows as plain text | Missing `https://` | Add it; links without it are deliberately not linked |
| A photo doesn't show | Uploaded as SVG or HEIC, or path typed by hand | Upload JPG, PNG, GIF, or WebP through the form |
| Photos inside write-ups broken on a project site | `baseurl` set | Use a `USERNAME.github.io` repository, or edit the paths to include the base |
| A video shows as a plain link | The link isn't a standard YouTube link | Use YouTube's Share → Copy link |
| Download PDF gives a 404 | The PDF step failed and there's no committed fallback | Read the "CV PDF:" line in the build log; upload a fallback PDF in Settings |
| The PDF is outdated | The PDF step kept the old copy | The "CV PDF:" log line says why (too small, too few pages, Chrome failed) |
| BibTeX file missing or empty | `make_bib.py` failed (it never blocks the publish) | Check that step in the build log |
| Fetch DOI metadata shows errors for some DOIs | Typo in the DOI, or a DOI Crossref doesn't hold (for example DataCite) | Check the DOI at `https://doi.org/<doi>` |
| Pages CMS can't see the repository | The GitHub App isn't installed for it | github.com → Settings → Applications → Pages CMS → Configure → add the repository |
| Pages CMS shows no forms or an error | `.pages.yml` has a YAML error (often indentation) | Undo your last change to it on GitHub, or paste it into a YAML checker to find the line |
| Changes in a pull request don't appear | Not merged yet | Merge it; only `main` publishes |
| Dependabot pull requests pile up | Monthly updates to the workflow Actions | Merge each one when its check build is green |
| Menu item missing | `menu: false`, or the page file is missing `menu_order` | Section pages → *Show in the menu* and a number |

---

## 13. Checklists

### Launch

- [ ] Repository named `USERNAME.github.io`, public, created from the template (not forked)
- [ ] Pages source: GitHub Actions; first publish green
- [ ] `_config.yml`: title, description, url, timezone
- [ ] Pages CMS connected (GitHub App limited to this repository)
- [ ] Settings: name, titles, photo, tagline, email, ORCID, links, BibTeX prefix
- [ ] Home page bio; section intros; unused sections hidden
- [ ] `cv_config.yml` and `.pages.yml` drop-downs in step
- [ ] CV data loaded and checked against the original
- [ ] Sample projects, post, and CV items replaced or deleted
- [ ] Generated PDF checked; fallback PDF uploaded; PDF size checks raised
- [ ] `CROSSREF_MAILTO` repository variable (optional)
- [ ] Branch ruleset (no deletion, no force push); Dependabot alerts; secret scanning
- [ ] Viewed on a phone, in dark mode, and printed the CV page

### Every few months

- [ ] Fold in Add · items (7.4); update funding totals
- [ ] Merge Dependabot pull requests
- [ ] Compare Google Scholar and ORCID with the Publications page
- [ ] Archive finished projects
- [ ] Re-read the home page bio

---

## 14. Appendix: CV data field reference

All values are text unless noted. Quote years (`'2024'`). Blank fields can be `''` or left out.

**positions.yml** (list): `group` (one of `position_groups`), `years`, `title`, `unit`, `organization`, `location`.

**education.yml** (list): `year`, `degree`, `field`, `focus` (for example Dissertation or Thesis), `institution`, `location`.

**administration.yml** (list): `role` (for example "As Department Chair"; the Service page drops a leading "As "), `years`, `highlights` (list of sentences).

**funding.yml** (object): `legend` (one line); `summary` (list of `location`, `funding_k` (number), `career_total_k` (number)); `grants` (list of `period` (one of `grant_periods`), `years`, `title`, `sponsor`, `role` (PI, Co-PI, KP), `amount_k`, `notes`).

**publications.yml** (list): `type` (section 8.1), `number` (number, within type, highest = newest), `year`, `citation` (shown), `link` (https://…), `doi` (bare, like `10.1234/abcd`), `title`, `authors` (`Family, G. I.; Family, G.`), `venue`, `orcid_type` (optional override), `openalex_id` (optional).

**press.yml** (list): `kind` (`news` or `popular_press`), `number` (within kind), `year`, `title_or_citation`, `outlet`, `author` (for news about you), `url`, `notes`.

**teaching.yml** (object): `terminology_notes` (list of lines); `terminology` (list of `code`, `meaning`, `institution`); `course_development` (list of `institution`, `course`, `years`, `description`); `courses_taught` (list of `institution`, `course`, `title`, `terms`); `courses_by_term` (list of `institution`, `term`, `courses`). Every `institution` is one of `institutions`.

**theses.yml** (list): `years` (academic years), `year` (finished), `student`, `title`, `type` (Ph.D. dissertation, MS thesis, capstone…), `role`, `unit`, `institution`, `notes`.

**service.yml** (list): `scope` (one of `service_scopes`), `years` (several ranges separated by `; ` print one per line), `role`, `organization`, `notes`.

**awards.yml** (list): `year`, `title`, `organization`, `notes`, `link`.

**Add files** (`_data/cv_new/`): the same fields as their master list, minus `number` (and, for publications, minus the export fields). An empty file is `[]`.

**settings.yml:** `name`, `short_name`, `title_line`, `affiliations` (list of `role`, `name`, `url`), `tagline`, `pronouns`, `photo`, `email`, `office`, `phone`, `cv_pdf`, `orcid`, `orcid_qr`, `job_title`, `employer`, `employer_url`, `honorific_suffix`, `bib_key_prefix`, `links` (list of `label`, `url`; the home page shows the first five).

---

*This starter grew out of one professor's site, rebuilt in 2026 with an AI coding assistant. It's yours now: change anything.*
