# Contributing

Cigar box juggling is a pretty obscure art. Documentation is thin and scattered, there's no agreed terminology, and the few books on the subject are long out of print. I started this site to try and pull that knowledge into one place, but I'm not an expert, and there's plenty of tricks and variants I can't demonstrate because I can't do them (yet).

So this project leans on other people knowing things I don't, which is why contribution is encouraged.

## What's useful

All of this counts as a contribution:

- **Resources** - books, articles, forum threads, anything that documents cigar box technique or history.
- **DIY** - resources on how to make your own cigar boxes - there are a couple on the homepage.
- **Video tutorials** - links to other people's videos that explain a trick better than I currently do, or cover something not on the site at all.
- **People to watch** - performers or teachers worth pointing people towards.
- **Corrections** - since there's no definitive terminology, I make a lot of names up as I go. If you know the "real" name for something, or I've got a technique description wrong, please say so.
- **Missing tricks and variants** - even just "this exists, here's roughly what it looks like" is a useful starting point, even if you can't write the full description yourself.

If you're looking for somewhere to start, [TODO.md](TODO.md) is the working list of tricks still to be recorded.

## You don't need to know how to code

If you've got something useful - a link, a correction, a trick idea, a video - open an issue and describe it. You don't need to touch anything if you don't want to. I'll handle turning it into an actual page on the site.

## If you do want to contribute directly

Tricks live as data, not hand-written HTML — one YAML file per trick in `data/patterns/`. The schema is documented in a comment at the top of any existing file in there, roughly:

```yaml
slug: end-box-turns       # required, matches the filename
title: End Box Turns      # required
description: >            # required
  ...
difficulty: beginner      # required: beginner | intermediate | advanced
tags: [turns]              # required, can be empty
video: demo.mp4            # optional, filename in data/videos/<slug>/
caption: A short caption   # optional
variants:                  # optional
  - name: Quarter Turn
    description: ...
    video:                # optional
    caption:               # optional
```

If you're adding a video clip alongside a trick, drop it in `data/videos/<slug>/`, reference the filename from the YAML, and run the build. `data/videos/` is gitignored, so the copy to commit is the one the build puts in `docs/patterns/<slug>/`. `scripts/extract-snippet.sh` can cut a clip from a longer source video and crop it to frame the action — see the comment at the top of that script for usage. This is intended to crop videos into a nice format for playback on the website.

Performances (the curated list of other people's videos worth watching) work the same way — one YAML file per video in `data/performances/`, schema documented in `data/performances/README.md`.

Open a pull request with your changes, or just open an issue with what you'd like to add.

## Using an LLM

Using an AI assistant to help with a contribution is fine (I use Claude on this site myself). The guidelines are in [AGENTS.md](AGENTS.md) - please read them and point your assistant at them.
