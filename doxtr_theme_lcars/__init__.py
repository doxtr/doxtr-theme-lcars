"""
Doxtr Brand Theme — LCARS (Star Trek PADD / Library Computer Access & Retrieval).

Pairs classic Okuda LCARS amber (``#FF9C33``), galactic lilac (``#CC99FF``),
ice blue (``#7FB8FF``), and warm peach (``#FFCC99``) on deep space-void black
(``#05060A`` / ``#0E111A``) in dark mode with a Starfleet Daylight Technical
Manual light mode (``#964500`` ochre amber, ``#61348C`` Starfleet violet on
``#F6F3EC`` / ``#ECE6DA``), bundled static Antonio / Barlow / Share Tech Mono
fonts, and multi-layout orchestration across HTML, EPUB3, and LuaLaTeX PDF.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from doxtr_theme_core import (
    BrandConfig,
    ColorPalette,
    FontSpec,
    ThemeSpec,
    register_brand_theme,
    setup_brand_theme,
)

__version__ = "0.1.1"

PACKAGE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = PACKAGE_DIR / "assets"
FONTS_DIR = PACKAGE_DIR / "fonts"

# ---------------------------------------------------------------------------
# LCARS Color Constants (Dark Mode: Classic TNG / VOY PADD)
# ---------------------------------------------------------------------------
LCARS_VOID = "#05060A"
LCARS_PANEL = "#0E111A"
LCARS_PANEL_ALT = "#161B28"
LCARS_BORDER_DARK = "#2D384F"
LCARS_TEXT_DARK = "#F2EFE9"
LCARS_MUTED_DARK = "#B4A99A"
LCARS_CODE_BG_DARK = "#090C14"
LCARS_CODE_FG_DARK = "#EFECE6"

LCARS_AMBER = "#FF9C33"
LCARS_LILAC = "#CC99FF"
LCARS_ICE_BLUE = "#7FB8FF"
LCARS_PEACH = "#FFCC99"
LCARS_TEAL = "#52D9A8"
LCARS_SUNFLOWER = "#FFC845"
LCARS_RED_ALERT = "#FF5C5C"
LCARS_LINK_DARK = "#8AC4FF"

# ---------------------------------------------------------------------------
# LCARS Color Constants (Light Mode: Starfleet Daylight Technical Manual)
# ---------------------------------------------------------------------------
MANUAL_PAGE = "#F6F3EC"
MANUAL_PANEL = "#ECE6DA"
MANUAL_PANEL_ALT = "#E2DACB"
MANUAL_BORDER = "#BEB4A2"
MANUAL_TEXT = "#141722"
MANUAL_MUTED = "#4A4E5E"

OCHRE_AMBER = "#964500"
STARFLEET_VIOLET = "#61348C"
COBALT_INFO = "#1F4B99"
TERRACOTTA_ACCENT = "#963824"
SCIENCE_TEAL = "#0A644C"
BRASS_WARNING = "#7D4D00"
ALERT_CRIMSON = "#AB2020"
COBALT_LINK = "#1B4794"

LCARS_DARK_SWATCHES: dict[str, str] = {
    "lcars_void": LCARS_VOID,
    "lcars_panel": LCARS_PANEL,
    "lcars_amber": LCARS_AMBER,
    "lcars_lilac": LCARS_LILAC,
    "lcars_ice": LCARS_ICE_BLUE,
    "lcars_peach": LCARS_PEACH,
    "lcars_teal": LCARS_TEAL,
    "lcars_red": LCARS_RED_ALERT,
}

LCARS_LIGHT_SWATCHES: dict[str, str] = {
    "lcars_void": MANUAL_TEXT,
    "lcars_panel": MANUAL_PANEL,
    "lcars_amber": OCHRE_AMBER,
    "lcars_lilac": STARFLEET_VIOLET,
    "lcars_ice": COBALT_INFO,
    "lcars_peach": TERRACOTTA_ACCENT,
    "lcars_teal": SCIENCE_TEAL,
    "lcars_red": ALERT_CRIMSON,
}

LCARS_LIGHT_PALETTE = ColorPalette(
    primary=OCHRE_AMBER,
    secondary=STARFLEET_VIOLET,
    info=COBALT_INFO,
    success=SCIENCE_TEAL,
    warning=BRASS_WARNING,
    danger=ALERT_CRIMSON,
    page=MANUAL_PAGE,
    text=MANUAL_TEXT,
    text_muted=MANUAL_MUTED,
    surface=MANUAL_PANEL,
    surface_alt=MANUAL_PANEL_ALT,
    border=MANUAL_BORDER,
    accent=TERRACOTTA_ACCENT,
    extra={
        "link": COBALT_LINK,
        "code_bg": MANUAL_PANEL,
        "code_fg": MANUAL_TEXT,
        **LCARS_LIGHT_SWATCHES,
    },
)

LCARS_DARK_PALETTE = ColorPalette(
    primary=LCARS_AMBER,
    secondary=LCARS_LILAC,
    info=LCARS_ICE_BLUE,
    success=LCARS_TEAL,
    warning=LCARS_SUNFLOWER,
    danger=LCARS_RED_ALERT,
    page=LCARS_VOID,
    text=LCARS_TEXT_DARK,
    text_muted=LCARS_MUTED_DARK,
    surface=LCARS_PANEL,
    surface_alt=LCARS_PANEL_ALT,
    border=LCARS_BORDER_DARK,
    accent=LCARS_PEACH,
    extra={
        "link": LCARS_LINK_DARK,
        "code_bg": LCARS_CODE_BG_DARK,
        "code_fg": LCARS_CODE_FG_DARK,
        **LCARS_DARK_SWATCHES,
    },
)

LCARS_FONTS = FontSpec(
    main_font="Barlow",
    main_font_options="",
    sans_font="Antonio",
    sans_font_options="Scale=MatchLowercase",
    mono_font="Share Tech Mono",
    mono_font_options="Scale=MatchLowercase",
    main_font_size="11pt",
    css_body_stack="'Barlow', system-ui, -apple-system, 'Segoe UI', sans-serif",
    css_heading_stack="'Antonio', 'Barlow', system-ui, sans-serif",
    css_mono_stack="'Share Tech Mono', ui-monospace, 'Cascadia Mono', monospace",
    fonts_dirs=(str(FONTS_DIR),),
    registered_families={
        "Barlow": {
            "dir": str(FONTS_DIR),
            "upright": "Barlow-Regular.ttf",
            "bold": "Barlow-Bold.ttf",
            "italic": "Barlow-Italic.ttf",
            "bold_italic": "Barlow-BoldItalic.ttf",
            "extra_faces": [
                {"file": "Barlow-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "Barlow-SemiBold.ttf", "weight": 600, "style": "normal"},
            ],
            "options": "",
        },
        "Antonio": {
            "dir": str(FONTS_DIR),
            "upright": "Antonio-Regular.ttf",
            "bold": "Antonio-Bold.ttf",
            "italic": "Antonio-Regular.ttf",
            "bold_italic": "Antonio-Bold.ttf",
            "extra_faces": [
                {"file": "Antonio-Light.ttf", "weight": 300, "style": "normal"},
                {"file": "Antonio-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "Antonio-SemiBold.ttf", "weight": 600, "style": "normal"},
            ],
            "options": "Scale=MatchLowercase",
        },
        "Share Tech Mono": {
            "dir": str(FONTS_DIR),
            "upright": "ShareTechMono-Regular.ttf",
            "bold": "ShareTechMono-Regular.ttf",
            "italic": "ShareTechMono-Regular.ttf",
            "bold_italic": "ShareTechMono-Regular.ttf",
            "options": "Scale=MatchLowercase",
        },
    },
    heading_fonts={
        "part": "Antonio",
        "chapter": "Antonio",
        "section": "Antonio",
        "subsection": "Antonio",
        "subsubsection": "Barlow",
    },
)

LCARS_BRANDING = BrandConfig(
    name="lcars",
    display_name="Doxtr LCARS",
    short_name="LCARS",
    logo_light=str(ASSETS_DIR / "lcars_logo_light.png"),
    logo_dark=str(ASSETS_DIR / "lcars_logo_dark.png"),
    favicon=str(ASSETS_DIR / "lcars_favicon.png"),
    tagline="Library Computer Access & Retrieval — Documentation with Starfleet precision",
    footer_text="Styled with Doxtr LCARS",
    repository_url="https://github.com/doxtr/doxtr-theme-lcars",
)

LCARS_HTML_OPTIONS: dict[str, Any] = {
    "show_prev_next": True,
    "show_toc": True,
    "show_nav": True,
    "navigation_depth": 4,
    "navigation_expand": "current",
    "navigation_layout": "split",
    "color_scheme_toggle": True,
    "color_scheme_shortcut": "t",
    "show_full_width_toggle": True,
    "show_sidebar_toggles": True,
    "show_search_button": True,
    "search_shortcut": "/",
    "skip_link_label": "Skip to main content",
    "repo_url": LCARS_BRANDING.repository_url,
    "tagline": LCARS_BRANDING.tagline,
    "announcement_banner": "",
}

LCARS_EPUB_OPTIONS: dict[str, Any] = {
    "embed_fonts": True,
    "auto_cover": True,
    "dark_images": True,
    "image_brightness_threshold": 0.62,
    "cover_style": {
        "light": {
            "background_color": MANUAL_PAGE,
            "surface_color": MANUAL_PANEL,
            "accent_color": OCHRE_AMBER,
            "secondary_color": STARFLEET_VIOLET,
            "info_color": COBALT_INFO,
            "title_color": MANUAL_TEXT,
            "muted_color": MANUAL_MUTED,
            "subtitle": LCARS_BRANDING.tagline,
        },
        "dark": {
            "background_color": LCARS_VOID,
            "surface_color": LCARS_PANEL,
            "accent_color": LCARS_AMBER,
            "secondary_color": LCARS_LILAC,
            "info_color": LCARS_ICE_BLUE,
            "title_color": LCARS_TEXT_DARK,
            "muted_color": LCARS_PEACH,
            "subtitle": LCARS_BRANDING.tagline,
        },
    },
}


def _lcars_admon(bg_token: str, icon_bg_expr: str | None = None) -> dict[str, str]:
    """Build color/font-only admonition overrides backed by LCARS tokens."""
    icon_bg = icon_bg_expr or f"dd:{bg_token}"
    return {
        "title_background_color": f"dd:{bg_token}",
        "title_icon_box_background_color": icon_bg,
        "title_font_color": f"dd:{bg_token}:contrast:fg:page",
        "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
        "title_font": "Antonio",
        "content_background_color": "dd:surface",
        "content_background_color_nested": "dd:surface_alt",
        "content_font_color": "dd:text",
        "content_font": "Barlow",
    }


def _lcars_need_variant(token: str) -> dict[str, str]:
    """Build color/font-only need overrides backed by LCARS tokens."""
    return {
        "title_background_color": f"dd:{token}",
        "title_font_color": f"dd:{token}:contrast:fg:page",
        "title_color": f"dd:{token}:contrast:fg:page",
        "title_icon_color": f"dd:{token}:contrast:fg:page",
        "title_font": "Antonio",
        "segmentation_color": f"dd:{token}",
        "metadata_background_color": "dd:surface",
        "metadata_key_color": f"dd:{token}",
        "metadata_key_font": "Antonio",
        "metadata_font_color": "dd:text_muted",
        "metadata_font": "Barlow",
        "content_background_color": "dd:page",
        "content_font_color": "dd:text",
        "content_font": "Barlow",
    }


# Strictly colors, fonts, and branding — layout geometry lives in doxtr-pdf-layout-lcars/atlas/core.
LCARS_PDF_DEFAULTS: dict[str, Any] = {
    "semantic_palette": {
        **LCARS_LIGHT_PALETTE.to_semantic_dict(),
        "dark": LCARS_DARK_PALETTE.to_semantic_dict(),
    },
    "globals": {
        "light": {
            "main_font": LCARS_FONTS.main_font,
            "main_font_options": LCARS_FONTS.main_font_options,
            "sans_font": LCARS_FONTS.sans_font,
            "sans_font_options": LCARS_FONTS.sans_font_options,
            "mono_font": LCARS_FONTS.mono_font,
            "mono_font_options": LCARS_FONTS.mono_font_options,
            "main_font_size": LCARS_FONTS.main_font_size,
            "footer_logo": LCARS_BRANDING.logo_light,
            "wcag_level": 4.5,
        },
        "dark": {
            "footer_logo": LCARS_BRANDING.logo_dark,
            "wcag_level": 4.5,
        },
    },
    "title_page": {
        "page_color": "dd:page",
        "title_font": "Antonio",
        "title_color": "dd:this:page_color:contrast:fg:text:aaa",
        "subtitle_font": "Antonio",
        "subtitle_color": "dd:this:page_color:contrast:fg:secondary",
        "author_font": "Barlow",
        "author_color": "dd:this:page_color:contrast:fg:text:aaa",
        "date_font": "Share Tech Mono",
        "date_color": "dd:this:page_color:contrast:fg:text_muted",
        "release_version_font": "Share Tech Mono",
        "release_version_color": "dd:this:page_color:contrast:fg:info",
    },
    "headings": {
        "chapter": {
            "font": "Antonio",
            "color": "dd:primary",
            "line_color": "dd:secondary",
            "number_font": "Antonio",
            "number_color": "dd:primary",
        },
        "section": {
            "font": "Antonio",
            "color": "dd:secondary",
            "number_font": "Antonio",
            "number_color": "dd:secondary",
        },
        "subsection": {
            "font": "Antonio",
            "color": "dd:primary",
            "number_font": "Antonio",
            "number_color": "dd:primary",
        },
        "subsubsection": {
            "font": "Barlow",
            "color": "dd:text_muted",
            "number_font": "Barlow",
            "number_color": "dd:text_muted",
        },
    },
    "parts": {
        "font": "Antonio",
        "color": "dd:primary",
        "number_font": "Antonio",
        "number_color": "dd:secondary",
        "number_part_font": "Antonio",
        "number_part_color": "dd:text_muted",
        "number_number_font": "Antonio",
        "number_number_color": "dd:secondary",
    },
    "epigraphs": {
        "font": "Barlow",
        "color": "dd:text_muted",
        "author_font": "Antonio",
        "author_color": "dd:primary",
    },
    "draft": {
        "color": "dd:border",
        "font": "Antonio",
    },
    "admonitions": {
        "generic": _lcars_admon("primary"),
        "note": _lcars_admon("info"),
        "tip": _lcars_admon("success"),
        "hint": _lcars_admon("secondary"),
        "important": _lcars_admon("primary"),
        "warning": _lcars_admon("warning"),
        "caution": _lcars_admon("accent"),
        "danger": _lcars_admon("danger"),
        "error": _lcars_admon("danger"),
        "attention": _lcars_admon("warning"),
        "seealso": _lcars_admon("secondary"),
    },
    "tables": {
        "generic": {
            "title_background_fade_mask_color": "dd:page",
            "header_background_color": "dd:primary",
            "header_font_color": "dd:primary:contrast:fg:page",
            "header_font": "Antonio",
            "row_color_odd": "dd:surface",
            "row_color_even": "dd:page",
            "title_background_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_font": "Antonio",
        },
    },
    "figures": {
        "generic": {
            "caption_background_color": "dd:surface",
            "caption_font_color": "dd:secondary",
            "caption_font": "Antonio",
        },
    },
    "code": {
        "generic": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:info",
            "title_font": "Antonio",
            "icon_color": "dd:info",
            "content_background_color": "dd:code_bg",
            "content_font_color": "dd:code_fg",
            "content_font": "Share Tech Mono",
            "border_color": "dd:border",
        },
        "bash": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:success",
            "icon_color": "dd:success",
            "border_color": "dd:border",
        },
        "sh": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:success",
            "icon_color": "dd:success",
            "border_color": "dd:border",
        },
        "python": {
            "title_background_color": "dd:secondary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "icon_color": "dd:secondary:contrast:fg:page",
            "border_color": "dd:secondary",
        },
    },
    "containers": {
        "default": {
            "title_font": "Antonio",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:primary:contrast:fg:page",
            "content_font": "Barlow",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "typewriter": {
            "title_font": "Share Tech Mono",
            "title_color": "dd:surface_alt",
            "title_font_color": "dd:text",
            "title_icon_color": "dd:primary",
            "content_font": "Share Tech Mono",
            "content_font_color": "dd:text",
            "content_background_color": "dd:page",
        },
        "highlight-section": {
            "title_font": "Antonio",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:secondary",
            "content_font": "Barlow",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "alice": {
            "title_font": "Antonio",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:primary:contrast:fg:page",
            "content_font": "Barlow",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "bob": {
            "title_font": "Antonio",
            "title_color": "dd:secondary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "title_icon_color": "dd:secondary:contrast:fg:page",
            "content_font": "Barlow",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "folder": {
            "title_font": "Antonio",
            "title_color": "dd:primary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "title_background_color": "dd:secondary",
            "content_font": "Barlow",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "shadow_color": "dd:border",
        },
    },
    "needs": {
        "generic": _lcars_need_variant("primary"),
        "req": _lcars_need_variant("secondary"),
        "spec": _lcars_need_variant("info"),
        "decision": _lcars_need_variant("success"),
        "risk": _lcars_need_variant("danger"),
    },
    "sidebar": {
        "border_color": "dd:secondary",
        "title_font": "Antonio",
        "title_background_color": "dd:secondary",
        "title_font_color": "dd:secondary:contrast:fg:page",
        "title_icon_color": "dd:secondary:contrast:fg:page",
        "subtitle_font": "Antonio",
        "subtitle_font_color": "dd:primary",
        "content_font": "Barlow",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "highlights": {
        "title_font": "Antonio",
        "title_font_color": "dd:primary",
        "border_color": "dd:secondary",
        "content_font": "Barlow",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "todo": {
        "title_font": "Antonio",
        "title_font_color": "dd:warning:contrast:fg:page",
        "title_background_color": "dd:warning",
        "content_font": "Barlow",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "topic": {
        "title_font": "Antonio",
        "title_font_color": "dd:primary:contrast:fg:page",
        "title_icon_color": "dd:primary:contrast:fg:page",
        "title_background_color": "dd:primary",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:secondary",
        "cutaway_fill_color": "dd:page",
        "content_font": "Barlow",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "contents": {
        "title_font": "Antonio",
        "title_font_color": "dd:primary:contrast:fg:page",
        "title_icon_color": "dd:primary:contrast:fg:page",
        "title_background_color": "dd:primary",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:secondary",
        "cutaway_fill_color": "dd:page",
        "content_font": "Barlow",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "toc": {
        "title_font": "Antonio",
        "title_color": "dd:primary",
        "chapter_font": "Antonio",
        "chapter_color": "dd:primary",
        "section_font": "Barlow",
        "section_color": "dd:secondary",
        "subsection_font": "Barlow",
        "subsection_color": "dd:text_muted",
        "dot_leader_color": "dd:border",
        "page_number_font": "Share Tech Mono",
        "page_number_color": "dd:primary",
    },
    "bibliography": {
        "title_font": "Antonio",
        "title_color": "dd:primary",
        "entry_font": "Barlow",
        "entry_color": "dd:text",
        "label_color": "dd:secondary",
        "label_font": "Share Tech Mono",
    },
    "index": {
        "title_font": "Antonio",
        "title_color": "dd:primary",
        "entry_font": "Barlow",
        "subentry_font": "Barlow",
        "letter_group_font": "Antonio",
        "letter_group_color": "dd:primary",
    },
    "glossary": {
        "term_font": "Antonio",
        "term_color": "dd:primary",
        "definition_font": "Barlow",
        "definition_color": "dd:text",
    },
    "links": {
        "inner_color": "dd:link",
        "outer_color": "dd:primary",
    },
}

LCARS_SWIFT_OPTIONS: dict[str, Any] = {
    "accent_color": LCARS_AMBER,
    "secondary_accent": LCARS_LILAC,
    "background_light": MANUAL_PAGE,
    "background_dark": LCARS_VOID,
    "surface_light": MANUAL_PANEL,
    "surface_dark": LCARS_PANEL,
    "text_light": MANUAL_TEXT,
    "text_dark": LCARS_TEXT_DARK,
    "font_body": LCARS_FONTS.main_font,
    "font_heading": LCARS_FONTS.sans_font,
    "font_mono": LCARS_FONTS.mono_font,
}

LCARS_AI_GUIDANCE = (
    "Doxtr LCARS translates Star Trek Starfleet PADD interfaces into technical documentation: "
    f"Dark mode anchors on space void ({LCARS_VOID}) / panel ({LCARS_PANEL}) with Okuda amber "
    f"({LCARS_AMBER}) primary, galactic lilac ({LCARS_LILAC}) secondary, and ice blue "
    f"({LCARS_ICE_BLUE}) telemetry. Light mode adapts the same sweep-elbow & pill grammar onto "
    f"Starfleet Technical Manual parchment ({MANUAL_PAGE} / {MANUAL_PANEL}) with high-contrast "
    f"ochre ({OCHRE_AMBER}) and violet ({STARFLEET_VIOLET}). Both modes use Antonio display "
    "headings, Barlow body text, and Share Tech Mono telemetry verified to WCAG AA (>= 4.5:1)."
)

LCARS_THEME_SPEC = ThemeSpec(
    name="lcars",
    default_layout="lcars",
    light=LCARS_LIGHT_PALETTE,
    dark=LCARS_DARK_PALETTE,
    fonts=LCARS_FONTS,
    branding=LCARS_BRANDING,
    dark_strategy="auto",
    wcag_level=4.5,
    ai_guidance=LCARS_AI_GUIDANCE,
    html_options=LCARS_HTML_OPTIONS,
    pdf_defaults=LCARS_PDF_DEFAULTS,
    epub_options=LCARS_EPUB_OPTIONS,
    swift_options=LCARS_SWIFT_OPTIONS,
    pygments_style="friendly",
    pygments_dark_style="monokai",
)

register_brand_theme(LCARS_THEME_SPEC)


def setup(app: Any) -> dict[str, Any]:
    """Sphinx extension entry point orchestrating LCARS across LCARS/Atlas/Core layouts."""
    register_brand_theme(LCARS_THEME_SPEC)
    resolved = setup_brand_theme(app, "lcars")
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
        "resolved_layouts": resolved,
    }


__all__ = [
    "__version__",
    "PACKAGE_DIR",
    "ASSETS_DIR",
    "FONTS_DIR",
    "LCARS_VOID",
    "LCARS_PANEL",
    "LCARS_PANEL_ALT",
    "LCARS_BORDER_DARK",
    "LCARS_TEXT_DARK",
    "LCARS_MUTED_DARK",
    "LCARS_CODE_BG_DARK",
    "LCARS_CODE_FG_DARK",
    "LCARS_AMBER",
    "LCARS_LILAC",
    "LCARS_ICE_BLUE",
    "LCARS_PEACH",
    "LCARS_TEAL",
    "LCARS_SUNFLOWER",
    "LCARS_RED_ALERT",
    "LCARS_LINK_DARK",
    "MANUAL_PAGE",
    "MANUAL_PANEL",
    "MANUAL_PANEL_ALT",
    "MANUAL_BORDER",
    "MANUAL_TEXT",
    "MANUAL_MUTED",
    "OCHRE_AMBER",
    "STARFLEET_VIOLET",
    "COBALT_INFO",
    "TERRACOTTA_ACCENT",
    "SCIENCE_TEAL",
    "BRASS_WARNING",
    "ALERT_CRIMSON",
    "COBALT_LINK",
    "LCARS_DARK_SWATCHES",
    "LCARS_LIGHT_SWATCHES",
    "LCARS_LIGHT_PALETTE",
    "LCARS_DARK_PALETTE",
    "LCARS_FONTS",
    "LCARS_BRANDING",
    "LCARS_HTML_OPTIONS",
    "LCARS_EPUB_OPTIONS",
    "LCARS_PDF_DEFAULTS",
    "LCARS_SWIFT_OPTIONS",
    "LCARS_AI_GUIDANCE",
    "LCARS_THEME_SPEC",
    "setup",
]
