import reflex as rx
from MB_Portfolio.components.navbar import navbar
from MB_Portfolio.styles.styles import BASE_STYLES

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.heading(
                "Welcome to My Portfolio",
                 font_size="4xl", 
                ),

            rx.text(
                "This is a simple portfolio website built with Reflex.",    
                font_size="4",
                color= "gray"
            ),

            rx.button(
                "My projects", 
                background_color="#3B82F6",
                color_scheme="blue", 
                color="white",
                spacing="4",
            ),

            align_items="center",
            padding="2em",
            spacing="4",

            min_height="100vh",
        ),
    )



app = rx.App(style=BASE_STYLES)
app.add_page(index, route="/")
