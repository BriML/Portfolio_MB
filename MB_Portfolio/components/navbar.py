import reflex as rx
from MB_Portfolio.styles.styles import PRIMARY_COLOR

def navbar() -> rx.Component:
    return rx.hstack(
        rx.text(
            "My portfolio",
            font_size="2xl",
            font_weight="bold",
            color=PRIMARY_COLOR,
        ),

        rx.spacer(),

        rx.hstack(
            rx.link("Home", href="/", font_size="lg", color=PRIMARY_COLOR),
            rx.link("About", href="/about", font_size="lg", color=PRIMARY_COLOR),
            rx.link("Projects", href="/projects", font_size="lg", color=PRIMARY_COLOR),
            rx.link("Contact", href="/contact", font_size="lg", color=PRIMARY_COLOR),
            spacing="4",
        ),

        position="sticky",
        top=0,
        background_color="rgba(15, 23, 42, 0.8)",
        backdrop_filter="blur(10px)",
        padding="1em 2em",
        z_index="999",
        width="100%",
    )
      
  
