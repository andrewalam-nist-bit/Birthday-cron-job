# Personal website

The whole site is one file, `index.html`, with the styles at the top and the content below. There is no build step, framework or JavaScript. The `files/` folder holds anything the page links to, such as the senior thesis PDF.

## Editing

- Open `index.html` in any text editor, or on GitHub click the file and then the pencil icon.
- **Add a link:** copy any line that starts with `<li>` and change the address, the title and the grey note:
  ```html
  <li><a href="https://example.com">Title</a> <span class="by">Author or source</span></li>
  ```
- **Add a sub-heading** such as a new media topic: copy an `<h3>` line and the `<ul>` list under it.
- **Add a section:** copy a whole `<section> … </section>` block.
- **Preview:** double-click `index.html` to open it in a browser, then refresh after each save.
- **Senior thesis:** save the PDF as `files/senior-thesis.pdf`, or change the link to match the file's name.

## Hosting (free)

The site is static, so any host works. Upload `index.html` and the `files/` folder.

- **GitHub Pages.** Create a public repository named `<your-username>.github.io` and upload the two items. The site appears at `https://<your-username>.github.io` within a minute or two. Any other public repository works too: go to Settings → Pages, then deploy from the `main` branch's root folder.
- **Netlify.** Drag the folder onto https://app.netlify.com/drop.
- **Cloudflare Pages.** Create a project and use "Direct upload" with the folder.

To use your own domain, buy it from any registrar and follow your host's custom-domain instructions. That usually means adding one or two DNS records.

## Still to fill in

These lines are marked `TODO` in `index.html`:

- the senior thesis PDF (`files/senior-thesis.pdf`)
- the restructuring course link
- the M&A group website
- the Shape of Society blog
- the direct episode link for Dan Sundheim on Invest Like the Best (it currently points to the show page)
- links for the three speaker events, if you want them linked
