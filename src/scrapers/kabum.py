from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from time import sleep

from drivers.driver import abrirNovaAba
from utils.arquivo import Arquivo

def kabum(nomeProduto, driver, caminhoArquivo):
	url = "https://www.kabum.com.br/"
	dados = {}
	dados_temp = {}

	# Entrar no site
	abrirNovaAba(driver, url)

	# Procurar o campo de busca e inserir o nome do produto
	campoBusca = WebDriverWait(driver, 30).until(
		EC.presence_of_element_located((By.ID, "inputBusca"))
	)
	campoBusca.clear()
	campoBusca.send_keys(nomeProduto)
	campoBusca.send_keys(Keys.RETURN)

	# Rola a página para carregar os produtos
	driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
 
	sleep(2)

	cardsProdutos = WebDriverWait(driver, 30).until(
		EC.presence_of_all_elements_located((By.XPATH, "//article[contains(@class, 'productCard')]"))
	)

	for index, produto in enumerate(cardsProdutos[0:10]):
		nome = produto.find_element(By.XPATH, ".//span[contains(@class, 'nameCard')]").text
		preco = produto.find_element(By.XPATH, ".//span[contains(@class, 'priceCard')]").text
		link = produto.find_element(By.XPATH, ".//a[contains(@class, 'productLink')]").get_attribute("href")

		dados_temp = {
			"Nome": nome,
			"Preco": preco,
			"Link": link,
		}

		dados[index] = dados_temp.copy()
		dados_temp.clear()

		print(f'''Produto {index + 1}:
	-> Nome: {nome}
	-> Preço: {preco}
	-> Link: {link}

{"-"*50}
''')
	Arquivo("Kabum", nomeProduto, dados, caminhoArquivo).salvarExcel()
