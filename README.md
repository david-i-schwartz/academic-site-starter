# Personal academic website starter

A free, fast personal website for academics: a home page, projects, publications, teaching, service, hobbies, a blog, and a full CV, all built from one set of data. You edit it in web forms (Pages CMS). GitHub builds and hosts it. The downloadable CV PDF rebuilds itself every time you save.

**Setting it up for the first time?** Read **[docs/GUIDE.md](docs/GUIDE.md)**. It walks through everything from creating a GitHub account to your first edit, and explains how every part works.

The rest of this page is the everyday cheat sheet, once the site is running.

---

## To change anything

1. Go to **[app.pagescms.org](https://app.pagescms.org)** and sign in with GitHub.
2. Open this repository.
3. Pick what you want to change from the menu on the left. Fill in the boxes. Hit **Save**.
4. Wait a minute or two, then reload the site. (Add `?v=1`, `?v=2`, and so on to the address if your browser shows an old copy.)

## Everyday jobs

| I want to… | Go to | Then |
|---|---|---|
| Write a blog post | **Blog posts** | Add an entry: title, date, then write. Photos go in through the toolbar's image button; a cover photo is optional. It appears on the Blog page, the home page, and the RSS feed. |
| Add a project, course, role, or hobby | **Projects & Interests** | Add an entry. *Title*, *Where it shows*, and *Status* are the ones that matter; everything else is optional. |
| Archive a project | **Projects & Interests** | Open it, set *Status* to Archived, Save. It moves to the Archived list by itself. |
| Add a how-to video | **How-to videos** | Title, YouTube link (Share, then Copy), and Teaching or Interests. Or add it inside a project's *Videos* list. |
| Add something that just happened: a paper or talk, a news item, a committee, a grant, or a student | The matching **Add ·** form | Add an item, Save. It shows on the site and the CV at once, above the numbered entries. Now and then, fold these into the main lists (see below). |
| Edit or add CV items with every detail | The matching **CV ·** form | Add or edit an item, Save. The CV, Publications, Teaching, and Service pages all rebuild from the same data. |
| Update the downloadable CV | Nothing to do | The PDF is rebuilt from the CV data on every publish. |
| Change my photo, title line, tagline, or links | **Settings** | Leave a box blank and that thing just doesn't show. |
| Change the bio on the home page | **Home page text** | Edit, Save. |
| Change a section's intro line or menu order | **Section pages** | Open the page, edit *Intro line* or *Place in the menu*. |

## Folding in the "Add ·" items

The **Add ·** forms keep the long CV lists easy to add to. When a few items have piled up, someone comfortable with a terminal (or an AI coding assistant) runs, on a branch:

```
python3 _tools/fold_in.py           # preview
python3 _tools/fold_in.py --write   # move them into _data/cv/ and number them
```

then opens a pull request. Nothing is lost if you never do this: the site reads both places.

## Tips

- Photos uploaded through a project form land in `photos/projects`; your portrait goes in `photos/site`. Phone photos are fine; smaller copies load faster.
- Pages CMS saves every change as a commit, so anything can be undone from the repository's history.
- If a save doesn't show up after five minutes, open the repository's **Actions** tab. A red ✗ means the build failed; click it to see why (see "Troubleshooting" in the guide).
