# Arav Apps & Games website

One website for all games and apps: the list, a page for each one, its privacy policy and support.

## Rules
1. Every game or app has its own folder and its own privacy page. Adding or changing one never touches the others.
2. An address that is in Play Console never changes. Do not rename or delete a folder, this repository or the GitHub username.
3. Before every upload run `python3 tools/build.py check`, and look at `git diff --stat`: only the pages you meant to change may be listed.
4. A privacy page must be true for the version people have now. When a game gets ads or accounts, update its privacy page and its forms in Play Console before the new version goes out.
5. No game code, signing keys or passwords here. This repository is public.

## Add a game or app
1. Copy a file in `tools/apps/`, give it a new `id` (this becomes the address) and fill it in.
2. Put `cover.webp` (1024 x 500), `icon.webp` (192 x 192) and `1.webp`, `2.webp`... in `<id>/img/`.
3. Run `python3 tools/build.py <id>`.

When an app is live, put its Google Play link in `play` and run the same command.
The support email is in `tools/site.json`. After changing it, run `python3 tools/build.py <id> privacy` for each app.
