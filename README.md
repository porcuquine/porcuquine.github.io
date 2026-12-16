# porcuquine.github.io

This repository is the source for the site. It is not published directly.
GitHub Pages publishes the artifact built from `public/` by the Pages workflow.

## Layout

- `src/essays/*.org`: source essays written in Org Mode
- `src/static/*.html`: hand-authored or legacy static pages copied into the published site
- `src/behind-the-scenes/*.html`: generated/captured process pages copied into the published site
- `src/transcripts/`: transcript or excerpt sources for reconstructed process pages
- `studies/after-you/`: recordings, score and instruments for *After You*
- `build/export-org.el`: batch Org-to-HTML exporter with minimal site defaults
- `Makefile`: builds the publishable site into `public/`
- `public/`: generated site artifact; ignored locally and rebuilt as needed
- `zips/`: generated zip archives; ignored locally and rebuilt as needed
- `.github/workflows/pages.yml`: GitHub Pages build/deploy workflow

## Build

Rebuild the published site locally:

```sh
make
```

This does four things:

1. exports the Org files listed in `ORG_FILES` from `src/essays/` to same-named `*.html` in `public/`
2. copies the static HTML pages listed in `STATIC_HTML` from `src/static/` into `public/`
3. copies the process pages listed in `BEHIND_SCENES_HTML` from `src/behind-the-scenes/` into `public/`
4. copies the Interplay and After You recordings into `public/audio/` and packages the After You source with Python 3

The [After You score](studies/after-you/README.md) can be rendered independently. The web build uses the finished MP3 and FLAC. It creates `public/After-You-Source.zip` from the score, instruments, studio and rendering notes.

The published Interplay edits are checked in. To reproduce them separately with NumPy and FFmpeg, run `python3 build/interplay-mix.py /tmp/interplay-edits`. The source is `Interplay.mp3` (Separate solos). The earlier recording discussed with Gemini is `Interplay-old.mp3`.

To remove generated output:

```sh
make clean
```

## Zip Archive

Generate a zip archive from the current built site:

```sh
make zip
```

This rebuilds `public/` as needed and writes a date-stamped archive to
`zips/porcuquine-site-YYYY-MM-DD.zip`. The `zips/` directory is ignored by git.
`make latest-zip` is an alias for the same task.

## Local Preview

Build the site and serve `public/` locally:

```sh
make
python3 -m http.server --directory public 8000
```

Then open:

```text
http://localhost:8000/
```

This is the reliable preview path. It uses the same generated files that the
GitHub Pages workflow deploys. Do not preview by opening `src/static/index.html`
directly; generated Org pages such as `committee.html` exist under `public/`,
not beside the source index.

## GitHub Pages

The site is intended to publish through GitHub Actions, not from the repository
root and not from `/docs`.

Repository setting to use:

- Pages source: `GitHub Actions`

The workflow installs Emacs on the runner, runs `make`, and deploys `public/`.

## Writing A New Org Essay

1. Add a new `src/essays/name.org` file.
2. Keep the Org source minimal unless you need custom HTML.
3. Add the source to `ORG_FILES` in `Makefile`.
4. Add any companion process page to `BEHIND_SCENES_HTML` in `Makefile`.
5. Add the rendered page to `src/static/index.html` when it should appear on the site.
6. Run `make`.
7. Preview from `public/`.
8. Commit the source changes. Do not commit `public/`.

## Behind-The-Scenes Link Pattern

Pieces with an associated ChatGPT transcript use this pattern:

- the rendered essay links to a separate “Behind the scenes” page
- the behind-the-scenes page links back to the rendered essay
- the behind-the-scenes page also links to the original ChatGPT conversation

### Transcript Helper

Use the helper to generate a behind-the-scenes page from a ChatGPT share URL:

```sh
python3 build/make-chatgpt-behind-scenes.py \
  --url "https://chatgpt.com/share/..." \
  --output src/behind-the-scenes/name-behind-the-scenes.html \
  --back-href name.html \
  --back-text "Essay Title" \
  --title "Essay Title - Behind the Scenes"
```

If the share page has already been saved locally, use `--input saved.html`
instead of `--url` and pass `--source-url` with the original ChatGPT share URL.
The helper preserves older rendered ChatGPT share HTML when available; for newer
ChatGPT share pages, it extracts the embedded conversation data and emits a
self-contained static transcript. The static transcript renderer handles the
small Markdown subset commonly emitted by ChatGPT, including emphasis, inline
code, links, lists, tables, blockquotes, writing-block drafts, and simple
LaTeX-style math. It converts ChatGPT citation markers to ordinary source links
when the share metadata includes them, and suppresses unresolved citation
markers rather than publishing ChatGPT's private citation-token glyphs.

Math in writing-block drafts is converted by default. If a particular ChatGPT
draft visibly failed to render its own math and the behind-the-scenes page
should preserve that source artifact, pass `--literal-writing-math N`, where
`N` is the 1-based writing block number. The helper fails generation if raw
math delimiters remain outside an explicitly literal writing block, or if a
math expression uses a LaTeX command the lightweight converter does not yet
support.

If the final assistant turn contains the essay text, the helper can also create
the Org source file:

```sh
python3 build/make-chatgpt-behind-scenes.py \
  --url "https://chatgpt.com/share/..." \
  --output src/behind-the-scenes/name-behind-the-scenes.html \
  --back-href name.html \
  --back-text "Essay Title" \
  --title "Essay Title - Behind the Scenes" \
  --essay-output src/essays/name.org \
  --essay-subtitle "Optional subtitle" \
  --essay-behind-href name-behind-the-scenes.html
```

The Org exporter uses the final ChatGPT writing block when one is present,
otherwise starts the exported piece at the first Markdown heading in the final
assistant turn. It infers the title from that heading, preserves Markdown hard
line breaks for verse, adds the site nav, and appends the behind-the-scenes
link.

After generating the files, add any generated Org essay to `ORG_FILES` and the
transcript page to `BEHIND_SCENES_HTML` in `Makefile` so they are built into
`public/`.

For the common case where the title and slug can be inferred, use the
repo-specific wrapper:

```sh
make add-chatgpt-piece URL="https://chatgpt.com/share/..."
```

This creates `src/essays/slug.org` and
`src/behind-the-scenes/slug-behind-the-scenes.html`, updates `Makefile`, and
adds the entry to `src/static/index.html`. The wrapper accepts the same URL
directly:

```sh
python3 build/add-chatgpt-piece.py "https://chatgpt.com/share/..."
```

Use `--title`, `--slug`, or `--force` with the Python wrapper when inference or
overwrite behavior needs to be controlled. Use `--subtitle` with the Python
wrapper, or `SUBTITLE="..."` with the Make target, when a piece needs a small
source or inspiration note below the title. For the rare case where a source
draft's raw math-rendering failure should be preserved, use
`LITERAL_WRITING_MATH="N"` with the Make target or `--literal-writing-math N`
with the Python wrapper.

### Codex Transcript Helper

Some pieces use a reconstructed or edited Codex transcript instead of a shared
ChatGPT conversation. Keep the transcript under `src/transcripts/`; it is source
material, not a public page by itself. Use `.txt` for the compact fenced format
or `.md` when the source is an edited Markdown transcript.

Two source forms are supported. A compact reconstruction may contain a fenced
`text` block whose turns use exact labels:

```text
User said:

...

Assistant said:

Piece Title

Finished piece body...
```

An edited Markdown transcript may instead place those same turn labels at the
top level, with an optional editorial note before the first turn. Fenced blocks
inside a turn are preserved as part of that turn and are not parsed as transcript
structure. The publishable assistant turn may begin with either the plain title
or a Markdown title heading such as `## Piece Title`.

For excerpts from longer sessions, include an explicit marker such as
`<context...>` at the start of the first shown user turn; the renderer escapes
it and lays it out as a structural elision marker in the behind-the-scenes HTML.

The publishable piece must appear as an assistant turn whose first nonblank line
is the piece title, either plain or as a Markdown heading. Add it with:

```sh
make add-codex-piece \
  TRANSCRIPT=src/transcripts/name-codex-transcript.txt \
  TITLE="Piece Title" \
  SLUG=name \
  PRESERVE_LINE_BREAKS=1 \
  SOURCE_LABEL="Session excerpt reconstruction"
```

This creates `src/essays/name.org` and
`src/behind-the-scenes/name-behind-the-scenes.html`, updates `Makefile`, and
adds the entry to `src/static/index.html`. Use `PRESERVE_LINE_BREAKS=1` for
poetry or other pieces where single newlines are part of the published form.
`SOURCE_LABEL` changes the provenance note in the behind-the-scenes page; omit
it for the default `Codex transcript reconstruction` label.

## Notes

- Root-level generated Org exports are no longer kept in the repository.
- If GitHub Pages ever drifts from local output, first compare the local build
  with the workflow logs, especially the Emacs version on the runner.
