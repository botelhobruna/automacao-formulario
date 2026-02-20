### 📝 Preenchimento Automático de Formulário
Projeto em Python que realiza o preenchimento automático de um formulário de teste.
<br><br>
#### 💡 Objetivo
Demonstrar de forma prática como interagir com um formulário web e seus diferentes tipos de campos e controles, incluindo inputs de textos e senhas, menus suspensos, datalists, checkboxes, radio buttons, cores e sliders.
<br><br>
#### 🎬 Demonstração de Execução
![Demonstração da Automação](./assets/demonstracao.gif)
<br><br>
#### 🛠️ Tecnologias Utilizadas
- Python 3
- Selenium
- WebDriver Manager
<br><br>
#### ✏️ Sobre o Projeto
Projeto desenvolvido durante estudos em automação web.<br>
Formulário utilizado: [Selenium Web Form](https://www.selenium.dev/selenium/web/web-form.html).
<br>
Conceitos e técnicas abordados neste código:
- Inicialização e configuração do Selenium WebDriver
- Localização de elementos com `.find_element` e `.find_elements`:<br>`By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.TAG_NAME`
- Interação com campos de texto e senha: `.send_keys()`
- Verificação de estado de campos: `.is_enabled()`, `.is_selected()`
- Interação com menus suspensos: objetos do tipo `Select`
- Leitura e preenchimento de datalists
- Manipulação de checkboxes e radio buttons
- Preenchimento de campos especiais: cores (`HEX`), datas dinâmicas (`MM/DD/YYYY`) e sliders
- Envio de arquivos para inputs
- Controle de teclas especiais: `Keys.TAB`, `Keys.ESCAPE`, `Keys.ARROW_RIGHT`
- Leitura de atributos de elementos com `.get_attribute()` e impressão de valores para depuração e conferência
<br><br>
#### ▶️ Como Executar

**1.** Certifique-se de ter o **Python 3 ou superior**, o **Git** e o **Google Chrome** instalados.

**2.** Clone este repositório na sua máquina e entre na pasta do projeto:
```
git clone https://github.com/botelhobruna/automacao-formulario.git

cd automacao-formulario
```

**3.** Instale as dependências:
```
python -m pip install selenium webdriver-manager
```

**4.** Execute o script:
```
python automacao_formulario.py
```

**5.** Ao executar, o navegador será aberto automaticamente e o formulário de teste será preenchido.
<br><br>
#### 📋 Campos Automatizados
O script realiza as seguintes interações:
- **Text input:** Preenche com "Teste Selenium"
- **Password:** Preenche com "123"
- **Textarea:** Insere o texto "Este texto foi preenchido automaticamente com Selenium."
- **Disabled input:** Confirma se o campo está realmente desabilitado. Se sim, imprime "O campo está desabilitado conforme esperado" no terminal. Se não, preenche o campo com "Texto de teste"
- **Readonly input:** Lê o conteúdo do campo e imprime no terminal
- **Dropdown (select):** Seleciona a opção **Two**, localizando-a pelo texto visível
- **Dropdown (datalist):** Obtém todas as sugestões contidas no datalist e seleciona a segunda opção disponível: **New York**
- **File input:** Envia um arquivo localizado na pasta `assets` do próprio projeto
- **Checkboxes:** Checa o status de cada checkbox e, se necessário, marca ou desmarca (conforme o título de cada uma)
- **Radio Buttons:** Seleciona a opção correta (primeiro radio button)
- **Color picker:** Envia o valor "#fbff00" (amarelo) no formato HEX
- **Date picker:** Envia a data atual de forma dinâmica
- **Example range:** Seleciona o ponto máximo do slider
- **Submit:** Clica para enviar o formulário<br><br>
Obs: O único campo não automatizado foi o botão **Return to index**.
<br><br>
---
#### 🎯 Possíveis adaptações futuras:
- **Modularização do código:** Separar interações em funções (`def`) para organização e reutilização.
- **Tratamento de exceções:** Tratar possíveis falhas na localização de elementos com `try/except`.
- **Integração com planilhas:** Ler dados de arquivos como `.csv` ou `.xlsx` para preencher múltiplos formulários automaticamente.
- **Uso de esperas explícitas:** Quando necessário, implementar `WebDriverWait` para aguardar condições específicas.
- **Execução headless:** Permitir rodar o navegador em modo invisível para uso em automações maiores.