import reflex as rx

config = rx.Config(
    app_name="Portfolio", #hice un cambio en el nombre de la app, verificar que cambio provoca 
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)