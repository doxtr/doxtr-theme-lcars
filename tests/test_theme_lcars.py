"""Tests for ``doxtr_theme_lcars`` brand theme, WCAG contrast, fonts, and layout orchestration."""

from __future__ import annotations

import builtins
import importlib.util
from pathlib import Path
from types import SimpleNamespace

from sphinx.application import Sphinx

from doxtr_theme_core import (
    collect_font_files,
    collect_theme_fonts,
    find_unbundled_css_fonts,
    generate_css_font_faces,
    get_ai_style_guidance,
    get_brand_theme,
    get_contrast_ratio,
    resolve_wcag_palette,
    validate_font_files,
)
from doxtr_html_layout_core import THEME_SPEC_FORBIDDEN_HTML_OPTIONS
import doxtr_theme_lcars as lcars_pkg


_FORBIDDEN_LAYOUT_GEOMETRY_KEYS = frozenset(
    {
        "style",
        "border_radius",
        "frame_width",
        "frame_arc",
        "show_mac_dots",
        "cutaway_depth",
        "before_skip",
        "after_skip",
        "headsep",
        "footskip",
        "headheight",
        "footheight",
    }
)


def _walk_dict_keys(node: object, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        for k, v in node.items():
            full = f"{prefix}.{k}" if prefix else str(k)
            if k in _FORBIDDEN_LAYOUT_GEOMETRY_KEYS:
                found.append(full)
            found.extend(_walk_dict_keys(v, full))
    return found


def test_lcars_spec_completeness_and_guardrails() -> None:
    spec = get_brand_theme("lcars")
    assert spec is lcars_pkg.LCARS_THEME_SPEC
    assert spec.name == "lcars"
    assert spec.default_layout == "lcars"
    assert spec.dark_strategy == "auto"
    assert spec.wcag_level == 4.5

    assert Path(spec.branding.logo_light).is_file()
    assert Path(spec.branding.logo_dark).is_file()
    assert Path(spec.branding.favicon).is_file()

    for forbidden in THEME_SPEC_FORBIDDEN_HTML_OPTIONS:
        assert not spec.html_options.get(forbidden), f"Forbidden HTML option set: {forbidden}"

    assert _walk_dict_keys(spec.pdf_defaults) == []

    guidance = get_ai_style_guidance("lcars")
    assert "#FF9C33" in guidance
    assert "#CC99FF" in guidance
    assert "Antonio" in guidance


def test_lcars_wcag_aa_contrast_light_and_dark() -> None:
    spec = lcars_pkg.LCARS_THEME_SPEC
    semantic_keys = ("primary", "secondary", "accent", "info", "success", "warning", "danger", "text", "text_muted", "link")
    for is_dark, raw in ((False, spec.light.to_semantic_dict()), (True, spec.dark.to_semantic_dict())):
        resolved = resolve_wcag_palette(raw, is_dark=is_dark, wcag_level=4.5)
        for bg in ("page", "surface", "surface_alt"):
            for fg in semantic_keys:
                ratio = get_contrast_ratio(resolved[fg], resolved[bg])
                assert ratio >= 4.5, f"{'dark' if is_dark else 'light'}: {fg} on {bg} = {ratio:.2f}"
                assert resolved[fg].upper() == raw[fg].upper(), (
                    f"{'dark' if is_dark else 'light'} {fg} shifted {raw[fg]} -> {resolved[fg]}"
                )
        for tok in ("primary", "secondary", "accent", "info", "success", "warning", "danger"):
            on_ratio = get_contrast_ratio(resolved[f"on_{tok}"], resolved[tok])
            assert on_ratio >= 4.5, f"{'dark' if is_dark else 'light'} on_{tok} = {on_ratio:.2f}"
        assert get_contrast_ratio(resolved["code_fg"], resolved["code_bg"]) >= 4.5


def test_lcars_bundled_static_fonts_and_no_fonttools_fallback(monkeypatch) -> None:
    spec = lcars_pkg.LCARS_THEME_SPEC
    fonts_dir = lcars_pkg.FONTS_DIR
    assert fonts_dir.is_dir()
    ttfs = sorted(fonts_dir.glob("*.ttf"))
    assert len(ttfs) == 12  # 5 Antonio + 6 Barlow + 1 ShareTechMono
    for lic in ("Antonio-OFL.txt", "Barlow-OFL.txt", "ShareTechMono-OFL.txt"):
        assert (fonts_dir / lic).is_file()

    reg = collect_theme_fonts(SimpleNamespace(doxtr_fonts={}), spec=spec)
    assert {e["name"] for e in reg} == {"Antonio", "Barlow", "Share Tech Mono"}
    assert len(collect_font_files(reg)) == 12
    validate_font_files(reg)
    assert find_unbundled_css_fonts(spec, reg) == []

    css = generate_css_font_faces(reg, url_prefix="fonts/")
    assert "font-family: 'Antonio';" in css
    assert "font-family: 'Barlow';" in css
    assert "font-family: 'Share Tech Mono';" in css
    assert "font-weight: 300;" in css
    assert "font-weight: 600;" in css

    orig_import = builtins.__import__

    def _no_fonttools(name, *args, **kwargs):
        if name == "fontTools" or name.startswith("fontTools."):
            raise ImportError("mocked no fontTools")
        return orig_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", _no_fonttools)
    reg_no_ft = collect_theme_fonts(SimpleNamespace(doxtr_fonts={}), spec=spec)
    assert {e["name"] for e in reg_no_ft} == {"Antonio", "Barlow", "Share Tech Mono"}
    assert len(collect_font_files(reg_no_ft)) == 12


def test_lcars_fallback_to_core_html_and_epub(tmp_path: Path) -> None:
    src = tmp_path / "src"
    src.mkdir()
    (src / "conf.py").write_text(
        "project = 'LCARS Core Fallback'\n"
        "extensions = ['doxtr_theme_lcars']\n"
        "doxtr_autoload_layouts = False\n",
        encoding="utf-8",
    )
    (src / "index.rst").write_text("LCARS Core\n==========\n\n.. note::\n\n   Hello LCARS.\n", encoding="utf-8")

    out_html = tmp_path / "out_html"
    app_html = Sphinx(str(src), str(src), str(out_html), str(tmp_path / "dt_h"), buildername="html")
    app_html.build()
    assert app_html.config.html_theme == "doxtr_core"
    tokens = (out_html / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")
    assert "#FF9C33" in tokens
    assert "#CC99FF" in tokens
    assert (out_html / "_static" / "fonts" / "Antonio-Bold.ttf").is_file()

    out_epub = tmp_path / "out_epub"
    app_epub = Sphinx(str(src), str(src), str(out_epub), str(tmp_path / "dt_e"), buildername="epub")
    app_epub.build()
    assert app_epub.config.epub_theme == "doxtr_epub_core"
    assert list(out_epub.glob("*.epub"))


def test_lcars_with_lcars_layouts_when_installed(tmp_path: Path) -> None:
    if importlib.util.find_spec("doxtr_html_layout_lcars") is None:
        return
    src = tmp_path / "src_full"
    src.mkdir()
    (src / "conf.py").write_text(
        "project = 'LCARS Full Suite'\n"
        "extensions = ['doxtr_theme_lcars']\n",
        encoding="utf-8",
    )
    (src / "index.rst").write_text("LCARS Suite\n===========\n\nSection\n-------\n\nBody text.\n", encoding="utf-8")

    out_html = tmp_path / "out_lcars_html"
    app = Sphinx(str(src), str(src), str(out_html), str(tmp_path / "dt_lh"), buildername="html")
    app.build()
    assert app.config.html_theme == "doxtr_lcars"
    assert "doxtr_html_layout_lcars" in app.extensions
    index_html = (out_html / "index.html").read_text(encoding="utf-8")
    assert "doxtr-lcars.css" in index_html
    assert "doxtr-lcars.js" in index_html

    if importlib.util.find_spec("doxtr_pdf_layout_lcars") is not None:
        out_pdf = tmp_path / "out_lcars_pdf"
        app_pdf = Sphinx(str(src), str(src), str(out_pdf), str(tmp_path / "dt_lp"), buildername="latex")
        app_pdf.build()
        assert "doxtr_pdf_layout_lcars" in app_pdf.extensions
        tex_files = list(out_pdf.glob("*.tex"))
        assert tex_files
        tex_txt = tex_files[0].read_text(encoding="utf-8")
        assert "Antonio" in tex_txt
        assert "doxtrLcarsPageFrame" in tex_txt

    if importlib.util.find_spec("doxtr_epub_layout_lcars") is not None:
        out_epub = tmp_path / "out_lcars_epub"
        app_ep = Sphinx(str(src), str(src), str(out_epub), str(tmp_path / "dt_le"), buildername="epub")
        app_ep.build()
        assert app_ep.config.epub_theme == "doxtr_epub_lcars"
        assert "doxtr_epub_layout_lcars" in app_ep.extensions
        assert any(out_epub.glob("*.epub"))


def test_lcars_navigation_defaults_and_tree_override(tmp_path: Path) -> None:
    assert lcars_pkg.LCARS_HTML_OPTIONS["navigation_expand"] == "current"
    assert lcars_pkg.LCARS_HTML_OPTIONS["navigation_layout"] == "split"
    if importlib.util.find_spec("doxtr_html_layout_lcars") is None:
        return

    def _build(name: str, conf_extra: str) -> Path:
        src = tmp_path / f"{name}_src"
        out = tmp_path / f"{name}_out"
        (src / "eco").mkdir(parents=True)
        (src / "conf.py").write_text(
            f'project = "LCARS Nav"\nextensions = ["doxtr_theme_lcars"]\n{conf_extra}\n',
            encoding="utf-8",
        )
        (src / "index.rst").write_text("Root\n====\n\n.. toctree::\n   :maxdepth: 2\n\n   eco/index\n", encoding="utf-8")
        (src / "eco" / "index.rst").write_text("Bundled Ecosystem\n=================\n\n.. toctree::\n   :maxdepth: 2\n\n   needs\n", encoding="utf-8")
        (src / "eco" / "needs.rst").write_text("sphinx-needs\n============\n\nNeeds body.\n", encoding="utf-8")
        Sphinx(str(src), str(src), str(out), str(tmp_path / f"{name}_dt"), buildername="html", freshenv=True).build()
        return out

    out_def = _build("lcars_def", "")
    def_eco = (out_def / "eco" / "index.html").read_text(encoding="utf-8")
    assert 'data-nav-expand="current"' in def_eco
    assert 'data-nav-layout="split"' in def_eco
    assert "doxtr-split-nav" in def_eco

    out_tree = _build("lcars_tree", 'doxtr_navigation_layout = "tree"\n')
    tree_html = (out_tree / "eco" / "needs.html").read_text(encoding="utf-8")
    assert 'data-nav-layout="tree"' in tree_html
    assert "doxtr-split-nav" not in tree_html

