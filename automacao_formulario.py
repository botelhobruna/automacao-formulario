# os: manipula caminhos de arquivos
import os
# datetime: lida com datas e horas
from datetime import datetime

# webdriver: módulo principal do Selenium para controlar navegadores
from selenium import webdriver
# ChromeDriverManager: baixa e gerencia a versão correta do ChromeDriver
from webdriver_manager.chrome import ChromeDriverManager
# Service: configura e inicia o serviço do ChromeDriver
from selenium.webdriver.chrome.service import Service
# By: permite localizar elementos na página (por ID, NAME, XPATH, etc.)
from selenium.webdriver.common.by import By
# Keys: simula teclas do teclado
from selenium.webdriver.common.keys import Keys
# Select: facilita a interação com elementos do tipo <select>
from selenium.webdriver.support.ui import Select


# Criar o serviço do ChromeDriver utilizando o webdriver-manager
# (Isso evita a necessidade de baixar e configurar o driver manualmente)
servico = Service(ChromeDriverManager().install())

# Inicializar o navegador Chrome usando o serviço configurado
navegador = webdriver.Chrome(service=servico)

# Acessar o formulário a ser preenchido
navegador.get('https://www.selenium.dev/selenium/web/web-form.html')


# Localizar o campo "Text input" com ".find_element" e pelo ID
# (por ordem de prioridade), e inserir um valor (.send_keys())
navegador.find_element(By.ID, 'my-text-id').send_keys('Teste Selenium')


# Localizar o campo "Password" e inserir um valor
# O elemento não tem ID, então localizaremos por NAME
navegador.find_element(By.NAME, 'my-password').send_keys('123')


# Localizar o campo "Textarea" e inserir um texto
navegador.find_element(
    By.NAME, 'my-textarea'
).send_keys("Este texto foi preenchido automaticamente com Selenium.")


# O próximo campo está desabilitado. Realizaremos a conferência com "is_enabled()"

# Localizar o campo "Disabled input" e armazená-lo em uma variável
disabled_input = navegador.find_element(By.NAME, 'my-disabled')

# Se não estiver habilitado, imprimiremos a mensagem seguinte
if not disabled_input.is_enabled():
    print('O campo "Disabled input" está desabilitado conforme esperado.')
# Caso contrário, enviaremos o texto seguinte
else:
    disabled_input.send_keys('Texto de teste')


# Localizar o campo "Readonly input". Como ele pode ser lido, mas não alterado, 
# vamos extrair seu atributo/valor e imprimi-lo no terminal
readonly = navegador.find_element(By.NAME, 'my-readonly')
print('Texto contido no campo "Readonly": ', readonly.get_attribute('value'))


# O campo "Dropdown (select)" é um menu suspenso do tipo Select
# Vamos criar o objeto Select e atribui-lo a uma variável para facilitar a interação
dropdown_select = Select(navegador.find_element(By.NAME, 'my-select'))

# Selecionar a opção desejada pelo texto visível
dropdown_select.select_by_visible_text("Two")


# O campo "Dropdown (datalist)" utiliza um datalist, que se comporta como um
# input. Diferente do Select, ele apenas exibe sugestões durante a digitação,
# ou seja, o campo aceita qualquer valor digitado, não apenas as opções sugeridas.
# Optamos por ler as sugestões e utilizar a segunda opção automaticamente

# Localizar o input associado ao datalist (elemento identificado no HTML)
# Atribuí-lo a uma variável para facilitar a interação
dropdown_datalist = navegador.find_element(By.ID, 'my-options')

# Obter todas as opções disponíveis no datalist, a partir do nome da tag
opcoes = dropdown_datalist.find_elements(By.TAG_NAME, 'option')

# Imprimir uma introdução e, em seguida, cada opção obtida
print('Opções disponíveis no datalist do campo "Dropdown (datalist)":')
for i, opcao in enumerate(opcoes):
    # Imprimir as opções utilizando um índice para melhor visualização
    print(f'{i+1}: {opcao.get_attribute("value")}')

# Armazenar o atributo da segunda opção em uma variável
valor_escolhido = opcoes[1].get_attribute('value')

# Armazenar o campo iterable do datalist em uma variável
datalist = navegador.find_element(By.NAME, 'my-datalist')

# Preencher o campo iterable do datalist com o valor escolhido
datalist.send_keys(valor_escolhido)

# Fechar o datalist com a tecla "tab" para não interferir nas 
# próximas interações da página
datalist.send_keys(Keys.TAB)


# O campo "File input" permite selecionar um arquivo local informando
# diretamente o caminho completo do arquivo por ".send_keys()"

# Obter o diretório do próprio script para montar o caminho do arquivo a ser enviado
diretorio_do_script = os.path.dirname(os.path.abspath(__file__))

# Montar o caminho completo do arquivo dentro da pasta "assets"
arquivo = os.path.join(diretorio_do_script, 'assets', 'envioteste.png')

# Enviar o caminho do arquivo para o input
navegador.find_element(By.NAME, 'my-file').send_keys(arquivo)


# Localizar a checkbox a ser marcada (Checked checkbox) e armazenar em uma variável
checkbox1 = navegador.find_element(By.ID, 'my-check-1')

# Checar se a checkbox já está marcada
if not checkbox1.is_selected():
    # Se não estiver, marcar com um clique utilizando ".click()"
    checkbox1.click()

# Localizar a checkbox a ser desmarcada (Default checkbox) e armazenar em uma variável
checkbox2 = navegador.find_element(By.ID, 'my-check-2')

# Checar se a checkbox está marcada
if checkbox2.is_selected():
    # Se estiver, desmarcar com um clique utilizando ".click()"
    checkbox2.click()


# Localizar o radio button a ser marcado (Checked radio) e selecioná-lo
# Como só é possível selecionar um por vez, um clique no correto é o suficiente
navegador.find_element(By.ID, 'my-radio-1').click()


# O campo "Color picker" (input type="color") aceita valores apenas no formato HEX

# Localizar o campo em questão e enviar a cor desejada (HEX)
navegador.find_element(By.NAME, 'my-colors').send_keys('#fbff00')


# No campo "Date picker" optamos por inserir a data atual de forma dinâmica

# Obter a data atual do sistema
data_atual = datetime.today()

# Converter a data para o formato aceito pelo input (MM/DD/YYYY)
data_formatada = data_atual.strftime("%m/%d/%Y")

# Preencher o campo de data com a data atual formatada
navegador.find_element(By.NAME, 'my-date').send_keys(data_formatada)

# Fechar o datepicker com a tecla "esc" (para não interferir nas próximas interações
# da página), enviando o comando ao elemento atualmente ativo
navegador.switch_to.active_element.send_keys(Keys.ESCAPE)


# O campo "Example range" inicia com um valor padrão definido pela página.
# Utilizaremos o valor atual (padrão), o valor máximo e o valor do passo do slider 
# (valor aplicado a cada movimento) para calcular quantos movimentos serão necessários 
# até atingirmos o limite máximo.

# Armazenar o slider em uma variável para facilitar a interação
slider = navegador.find_element(By.NAME, 'my-range')

# Clicar no slider para permitir o uso das teclas
slider.click()

# Obter como float o valor atual, o valor máximo permitido e o valor do passo
valor_atual = float(slider.get_attribute('value'))
valor_maximo = float(slider.get_attribute('max'))
valor_passo = float(slider.get_attribute('step'))

# Calcular quantos passos faltam até o máximo e transformar em um número inteiro (arredondado)
passos_restantes = round((valor_maximo - valor_atual) / valor_passo)

# Avançar o slider até o limite máximo, utilizando a seta direita do teclado
# conforme a quantidade calculada anteriormente
slider.send_keys(Keys.ARROW_RIGHT * passos_restantes)


# Localizar o botão de envio do formulário e clicar
navegador.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()


# Fechar o navegador
navegador.quit()