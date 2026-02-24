import pandas as pd
from datetime import datetime
from weasyprint import HTML
import os

class Arquivo:
	def __init__(self, site=None, nomeProduto=None, dados=None, caminhoArquivo=None):
		self.site = site
		self.nomeProduto = nomeProduto
		self.dados = dados
		self.caminhoArquivo = caminhoArquivo

	def salvarExcel(self):
		# Cria a tabela a partir dos dados coletados
		tabela = pd.DataFrame(columns=["Data", "Produto", "Preço", "Link"])

		for chave, valor in self.dados.items():
			nome = valor["Nome"]
			preco = float(valor["Preco"].replace("R$", "").replace(".", "").replace(",", "."))
			link = valor["Link"]

			tabela.loc[len(tabela)] = [
				datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
				nome,
				preco,
				link
			]

		# Ordena a tabela pelo preço em ordem crescente
		tabela = tabela.sort_values(by="Preço", ascending=True).reset_index(drop=True)

		# Salva a tabela em um arquivo Excel
		with pd.ExcelWriter(
			self.caminhoArquivo,
			mode="a",
			engine="openpyxl",
			if_sheet_exists="replace"
		) as writer:
			tabela.to_excel(writer, sheet_name=self.site.upper(), index=False)
		print(f"Dados salvos no arquivo: {self.caminhoArquivo}")
	
	def salvarHTML(self):
		# DataFrame
		df = pd.read_excel(self.caminhoArquivo, sheet_name=None)
		for df_sheet in df.values():
			df_sheet["Preço"] = df_sheet["Preço"].apply(lambda x: f'R$ {x:,.2f}'.replace(",", "X").replace(".", ",").replace("X", "."))	
		
		# Cria o conteúdo HTML
		html = """
<html>
<head>
<meta charset="utf-8">
<style>
body { font-family: Arial; }
table { border-collapse: collapse; width: 100%; margin-bottom: 30px; }
th, td { border: 1px solid #ccc; padding: 6px; text-align: center; }
h2 { background: #f2f2f2; padding: 10px; }
</style>
</head>
<body>

<h1>Relatório</h1>
"""
  
		# Adiciona cada DataFrame como uma tabela HTML
		for nome_sheet, df in df.items():
			html += f"<h2>{nome_sheet}</h2>"
			html += df.to_html(index=False)
   
		# Salva o HTML em um arquivo
		caminho_html = self.caminhoArquivo.replace(".xlsx", ".html")
		with open(caminho_html, "w", encoding="utf-8") as f:
			f.write(html)
   
		print(f"Dados salvos no arquivo: {caminho_html}")

	def salvarPDF(self):
		caminho_html = self.caminhoArquivo.replace(".xlsx", ".html")
		caminho_pdf = self.caminhoArquivo.replace(".xlsx", ".pdf")
		HTML(caminho_html).write_pdf(caminho_pdf)
		print(f"Dados salvos no arquivo: {caminho_pdf}")