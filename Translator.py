import flet as ft
 
def main(page: ft.Page):
 
    def cambiar(e):
        if idioma.value == "English":
            quote.value = "Love teaches you what money can never buy, and money shows you what love should never lose."
 
        if idioma.value == "Spanish":
            quote.value = "El amor te enseña lo que el dinero nunca podrá comprar, y el dinero te muestra lo que el amor no debería perder."
 
        if idioma.value == "Italian":
            quote.value = "L’amore ti insegna ciò che il denaro non può comprare, e il denaro ti mostra ciò che l’amore non dovrebbe mai perdere."
 
        page.update()
 
    quote = ft.Text("El Amor y El Dinero")
 
    idioma = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="English", label="English"),
            ft.Radio(value="Spanish", label="Spanish"),
            ft.Radio(value="Italian", label="Italian")
        ]),
        on_change=cambiar
    )
 
    page.add(
        quote,
        idioma
    )
 
ft.run(main=main)