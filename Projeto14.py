import flet as ft
import pandas as pd  # Vamos usar o pandas só pra guardar as notas

# Criando um DataFrame vazio para armazenar os resultados
notas_df = pd.DataFrame(columns=["Aluno", "Média", "Situação"])

def main(page: ft.Page):
    page.title = "📘 Calculadora de Médias"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = ft.ScrollMode.AUTO

    # Campos de entrada
    nome = ft.TextField(label="Nome do aluno", width=200)
    nota1 = ft.TextField(label="Nota 1", width=100)
    nota2 = ft.TextField(label="Nota 2", width=100)
    nota3 = ft.TextField(label="Nota 3", width=100)

    # Texto para mostrar o resultado
    resultado = ft.Text("", size=16, weight=ft.FontWeight.BOLD)

    # Tabela de exibição
    tabela = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Aluno")),
            ft.DataColumn(ft.Text("Média")),
            ft.DataColumn(ft.Text("Situação")),
        ],
        rows=[]
    )

    # Função para calcular a média
    def calcular_media(e):
        try:
            nome_aluno = nome.value.strip()
            n1 = float(nota1.value)
            n2 = float(nota2.value)
            n3 = float(nota3.value)

            media = round((n1 + n2 + n3) / 3, 2)
            situacao = "Aprovado 🎉" if media >= 7 else "Reprovado 😞"

            # Atualiza DataFrame com novo aluno
            global notas_df
            novo = pd.DataFrame({
                "Aluno": [nome_aluno],
                "Média": [media],
                "Situação": [situacao]
            })
            notas_df = pd.concat([notas_df, novo], ignore_index=True)

            # Atualiza tabela visual
            atualizar_tabela()

            resultado.value = f"{nome_aluno} → Média: {media} | {situacao}"
            page.update()
        except:
            resultado.value = "⚠️ Digite todas as notas corretamente!"
            page.update()

    # Atualiza a tabela na tela
    def atualizar_tabela():
        tabela.rows.clear()
        for _, linha in notas_df.iterrows():
            tabela.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(linha["Aluno"]))),
                        ft.DataCell(ft.Text(str(linha["Média"]))),
                        ft.DataCell(ft.Text(str(linha["Situação"]))),
                    ]
                )
            )
        page.update()

    # Botão de cálculo
    botao = ft.ElevatedButton(
        "Calcular Média",
        icon=ft.Icons.CALCULATE,
        on_click=calcular_media,
        bgcolor=ft.colors.BLUE_600,
        color=ft.colors.WHITE
    )

    # Layout
    page.add(
        ft.Text("📘 Sistema de Notas", size=24, weight=ft.FontWeight.BOLD),
        ft.Row([nome, nota1, nota2, nota3, botao]),
        resultado,
        ft.Divider(),
        tabela
    )

# Executar o app no navegador
ft.app(target=main, view=ft.WEB_BROWSER)