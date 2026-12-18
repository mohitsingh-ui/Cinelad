# Cinelad — Website

A fast, static marketing site for Cinelad. Plain HTML, CSS and JavaScript: no build step and no frameworks.

## Files
```
index.html        Home page (all sections)
css/style.css     Styles and the 4 themes
js/main.js        Portfolio list, client logos, theme switch, video player, contact form
assets/           Favicon and client logos (assets/clients/)
privacy.html, terms.html, 404.html, robots.txt, sitemap.xml
```

## Host on GitHub Pages
1. Create a new GitHub repository and upload **all files in this folder** to the root of the repository.
2. Open the repository's **Settings → Pages**. Under *Source*, choose **Deploy from a branch**, then pick `main` and `/ (root)`, and save.
3. After about a minute your site is live at `https://<username>.github.io/<repo>/`.
4. **Custom domain (cinelad.com):** in Settings → Pages, enter `www.cinelad.com` under *Custom domain*. At your domain provider, add a `CNAME` record for `www` pointing to `<username>.github.io`. Then tick **Enforce HTTPS**.

The site also works on Netlify, Vercel or Cloudflare Pages: drag the folder in, with no settings needed.

## Before you go live
- **Client logos:** copy your logo files from the current site into `assets/clients/` using these names:
  `honda.png, samsung.png, maruti.jpg, hcl.png, itel.jpg, rajputana.png, piaggio.png, idbi.avif`.
  If a file is missing, the site shows the brand name in its place.
- **Testimonials:** these were copied from the current site (in `index.html`, search for `TESTIMONIALS`). Replace them with real, named client quotes.
- **WhatsApp:** the form and buttons use +91 98995 91626. If WhatsApp runs on a different number, change `PHONE` at the top of `js/main.js`, plus the `wa.me` link in `index.html`.

## Add more work
Open `js/main.js` and add a line to the `WORK` list:
```js
{ id: "YOUTUBE_VIDEO_ID", title: "Brand — Campaign name", tag: "UGC" },
```
The ID is the part after `watch?v=` or `shorts/` in a YouTube link. Thumbnails load automatically.

## Themes
Visitors can pick a theme from the **Theme** button in the menu, and their choice is remembered:
- **Noir** (black and red, the default)
- **Ivory** (white and red)
- **Mono** (black and white)
- **Paper** (white and black)

To change the default, edit `data-theme="noir"` on the `<html>` tag in each HTML file.
