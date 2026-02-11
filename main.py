import flet as ft 

def main(page: ft.Page):
    page.title = "Meu Primeiro App Flet"
    page.bgcolor = "#c570fa"
    # bg = background color
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Loueny"),
        ft.ElevatedButton("Clique Aqui")

)

ft.run(main)
