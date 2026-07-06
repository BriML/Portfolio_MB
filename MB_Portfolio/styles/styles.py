import reflex as rx
BACKGROUND_COLOR = "#0F172A"
TEXT_COLOR = "#F8FAFC"
PRIMARY_COLOR = "#3B82F6"
ACCENT_COLOR = "#10B981"

BASE_STYLES = {
    "background_color": BACKGROUND_COLOR,
    "text_color": TEXT_COLOR,
    "font_family": "system_ui, sans-serif",

    rx.link: {
        "text_decoration": "none",
        "_hover": {
            "color": PRIMARY_COLOR,
        },
    }
}
