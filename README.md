# Outskirt Kids Lab — website

Static site for GitHub Pages. No build step.

## Files
- `index.html` — hub: hero, projects, lab log, about, contact form
- `podcast.html` — podcast project page (Spotify player + "Listen on" tags)
- `404.html` — not-found page
- `assets/js/config.js` — **the only file you edit**: projects, contact-form key, Spotify show ID, podcast platform links, socials
- `assets/css/okl.css` — styles (OKL design system: chalk / asphalt / yellow / blue / pink, 2px borders, hard shadows)
- `assets/img/` — logos, dividers, favicon, social share image

## Updating
- **Contact form:** messages go to `contactEmail`. Without a `web3formsKey`, Send opens the visitor's email app; add a free web3forms.com key later to send straight from the page.
- **Podcast live:** paste the Spotify show ID into `podcast.spotifyShowId`; paste each platform link into `podcast.platforms`. Change the project `status` to `"LIVE"`.
- **New project:** copy a `{ ... }` block in `projects`; copy `podcast.html` to a new page and edit its text.
- **Social share image:** after publishing, change the `og:image` line in each page to the full address, e.g. `https://USERNAME.github.io/assets/img/social.png`.

Fonts: Unbounded + Jost from Google Fonts (free, OFL). Logos and dividers are custom-drawn, font-free.
