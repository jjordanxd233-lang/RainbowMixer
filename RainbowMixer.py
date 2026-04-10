import flet as ft

def main(page: ft.Page):

    #FUNCTIONS
    def update(e):
        r = int(red.value)
        g = int(green.value)
        b = int(blue.value)

        page.bgcolor = f"#{r:02x}{g:02x}{b:02x}"
        text.value = f"RGB({r}, {g}, {b})"


    #PAGE SETUP
    page.title = "RGB App"


    #CONTROLS
    text = ft.Text("RGB(0, 0, 0)")

    red = ft.Slider(min=0, max=255, value=0, on_change=update)
    green = ft.Slider(min=0, max=255, value=0, on_change=update)
    blue = ft.Slider(min=0, max=255, value=0, on_change=update)

    page.add(text, red, green, blue)

ft.app(target=main)