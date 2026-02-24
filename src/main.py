from drivers.driver import criarDriver, fecharDriver
from utils.criarArquivoBase import ArquivoBase
from scrapers.kabum import kabum
from scrapers.mercadoLivre import mercadoLivre
from utils.arquivo import Arquivo
from utils.enviarEmail import enviarEmail

nomeProduto = input("Nome do Produto: ").strip().upper()
caminhoArquivo = ArquivoBase(nomeProduto).criarExcel()

if __name__ == "__main__":
    driver = criarDriver()
    kabum(nomeProduto, driver, caminhoArquivo)
    mercadoLivre(nomeProduto, driver, caminhoArquivo)
    fecharDriver(driver)
    Arquivo(caminhoArquivo=caminhoArquivo).salvarHTML()
    Arquivo(caminhoArquivo=caminhoArquivo).salvarPDF()
    enviarEmail(nomeProduto, caminhoArquivo)