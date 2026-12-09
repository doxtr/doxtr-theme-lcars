# doxtr-theme-lcars

**LCARS** is a Star Trek PADD-inspired brand theme for the [Doxtr](https://github.com/doxtr) documentation framework across **HTML**, **EPUB3**, and **LuaLaTeX PDF**.

## Palette & Visual Identity

- **Dark Mode**: Classic TNG/VOY deep space void (`#05060A` / `#0E111A`) with Okuda LCARS amber (`#FF9C33`), galactic lilac (`#CC99FF`), ice blue (`#7FB8FF`), warm peach (`#FFCC99`), and science teal (`#52D9A8`).
- **Light Mode**: Starfleet Daylight Technical Manual parchment (`#F6F3EC` / `#ECE6DA`) with high-contrast ochre amber (`#964500`), Starfleet violet (`#61348C`), cobalt blue (`#1F4B99`), and science emerald (`#0A644C`).
- **Typography**: Bundled static weights for **Antonio** (display/headings), **Barlow** (body), and **Share Tech Mono** (code/telemetry).
- **WCAG AA Verified**: Every foreground/background token pair passes `>= 4.5:1` contrast across `page`, `surface`, `surface_alt`, and pill chrome ink.

## Installation

```bash
pip install "doxtr-theme-lcars[lcars]"
```

## Usage

Enable `doxtr_theme_lcars` in your Sphinx `conf.py`:

```python
extensions = ["doxtr_theme_lcars"]
```

By default, `doxtr_theme_lcars` auto-loads the LCARS layout engines (`doxtr-html-layout-lcars`, `doxtr-pdf-layout-lcars`, `doxtr-epub-layout-lcars`) and falls back gracefully to `atlas` or `core` when layouts are disabled (`doxtr_autoload_layouts = False`).

In HTML builds using `doxtr-html-layout-lcars`, typing `redalert` anywhere outside inputs toggles Starfleet **Red Alert** mode!
