# Pravin Kumar Mahato: portfolio

[![PRAVIN, with a green wristband as the A and a snapped bank card as the I](images/home-2027.jpg)](https://piku020505.github.io/portfolio/)

Live: https://piku020505.github.io/portfolio/

**Contents**
- `index.html`: home page with all 24 projects. Type a word and the letters turn into objects from the project covers.
- `profit/`: the Profit+ quick-commerce case study.
- `previous.html`: the earlier single-file portfolio, with the full Profit+ case, two clickable prototypes
  (Smart Bundles, Scheduled Delivery), a unit-economics calculator and the 20-slide deck. Old `#/zepto` links still open it.

Plain HTML, no framework, no tracking.

## Edit your details
For the earlier version, open `previous.html`, find the `CONFIG` block near the bottom, and change it:

```js
const CONFIG = {
  name:     "Pravin Kumar Mahato",
  email:    "kumar02pravin@gmail.com",
  phone:    "",
  linkedin: "",   // add a full URL and the icon appears
  github:   "https://github.com/piku020505",
  resume:   ""    // add a URL or a path like "assets/resume.pdf"
};
```
Links left empty stay hidden.

## Run locally
Open `index.html` in a browser. (Or `python3 -m http.server` in this folder.)

## Deploy free on GitHub Pages
1. Push this folder to a GitHub repo.
2. Settings → Pages → Deploy from branch → `main` / root.
3. Your site is live at `https://<user>.github.io/<repo>/`.

## Credits and licenses
- Site code: MIT, see `LICENSE`.
- The Profit+ case study and slides in `assets/slides/` are an independent student
  project and are not affiliated with Zepto. Public facts are used as given in the deck.
