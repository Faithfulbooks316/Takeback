# Teleprompter

A phone app for reading a script and filming yourself at the same time. It runs
in the browser, installs to the home screen, and works offline after the first visit.

## What it does

- Scrolls your script next to a marker near the top of the screen, close to the lens
- Records video and sound while you read, with the countdown left out of the video
- Uploads scripts from Word (.docx) and text (.txt, .md) files
- Keeps a library of scripts, saved as you type
- Script builder: answer a few questions and get a script for a book promo, ad,
  how-to, devotional, story, or myth and fact video. It fills in templates; it is not AI.
- Sets speed in words per minute, and fits a script to 30, 60, 90 seconds or 3 minutes
- Makes a caption file (.srt) for each recording, timed from the scroll
- Keeps recordings after the app closes, until you delete them or the browser clears them
- Front or back camera, microphone choice, 720p or 1080p, mirror mode, Bluetooth remote keys

Nothing is uploaded. Scripts and videos stay on the device.

## Put it online

The camera only works over HTTPS, so the app needs a host.

**Cloudflare Pages:** Workers & Pages, create a Pages project, connect this repo,
framework preset None, build command empty, build output directory `app`.

**Netlify:** import this repo. `netlify.toml` already points at `app`.

Only the `app` folder is served. Each push to the repo updates the live app,
and installed phones pick up the new version the next time they open it online.

## Run it on a computer

```bash
python3 serve.py      # then open http://localhost:8000
```

## Build the buyer zip

```bash
python3 build.py https://your-live-link      # writes dist/teleprompter-v3.0.0.zip
```

The link goes into the buyer's START-HERE file. The zip holds only that file, the
license, and the app.

## Known limits

- iPhone records MP4. Android and desktop Chrome record MP4 or WebM, depending on the version.
- A website can't post to YouTube, TikTok or Instagram for you. Share opens the phone's share sheet.
- Caption timing follows the scroll, not your voice, so check it before posting.
