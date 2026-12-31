# Pravin Kumar Mahato — Product & UX portfolio

[![PROFIT? with a lemon as the O, beside a delivery bag holding one lemon](images/cover-2027.jpg)](https://piku020505.github.io/portfolio/#/zepto)

A single-file portfolio site (no framework, no build step, no tracking).

**Contents**
- Home: hero, project rows, contact.
- `#/zepto`: the Profit+ quick-commerce case study, with two clickable prototypes
  (Smart Bundles, Scheduled Delivery), a unit-economics "launch check" calculator,
  and a viewer for the full 20-slide deck.
- Light and dark mode (follows the system), keyboard accessible, respects reduced motion.

## Edit your details
Open `index.html`, find the `CONFIG` block near the bottom, and change it:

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
