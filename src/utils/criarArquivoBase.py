import pandas as pd
from datetime import datetime
import os

class ArquivoBase():
    def __init__(self, nomeProduto):
        # Pasta onde o projeto está localizado
        pastaProjeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        # Cria a pasta "arquivos" dentro do projeto caso não exista
        pastaArquivos = os.path.join(pastaProjeto, "arquivos")
        os.makedirs(pastaArquivos, exist_ok=True)

        # Nome do arquivo com base no nome do produto e data atual
        nomeArquivo = f"relatorio_{nomeProduto.lower().replace(' ', '_')}_{datetime.now().strftime('%d_%m_%Y')}"

        # Caminho completo do arquivo
        self.caminhoArquivo = os.path.join(pastaArquivos, nomeArquivo)
        
    def criarExcel(self):
        self.caminhoArquivo += ".xlsx"
        
        # Verifica se o arquivo já existe
        if os.path.exists(self.caminhoArquivo):
            return self.caminhoArquivo
        
        # Cria um arquivo Excel vazio
        df_vazio = pd.DataFrame()
        
        with pd.ExcelWriter(self.caminhoArquivo, engine="openpyxl") as writer:
            df_vazio.to_excel(writer, sheet_name="KABUM", index=False)
            df_vazio.to_excel(writer, sheet_name="MERCADO LIVRE", index=False)
    
        return self.caminhoArquivo