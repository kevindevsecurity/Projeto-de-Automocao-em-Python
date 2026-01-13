import pyautogui
import time
import pandas as pd # Importar tudo no começo é uma boa prática

pyautogui.PAUSE = 0.5

# Passo 1: Entrar no sistema da empresa
pyautogui.press("win")
time.sleep(1) # Espera o menu iniciar abrir
pyautogui.write("chrome")
pyautogui.press("enter")

# Espera o Chrome abrir antes de digitar o link
time.sleep(2) 

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.write(link)
pyautogui.press("enter")

# Pausa generosa para garantir que o site carregou
time.sleep(5) 

# Passo 2: Fazer login
# ATENÇÃO: Use o auxiliar.py para pegar SEU x e y aqui
pyautogui.click(x=877, y=471) 
pyautogui.write("pythonimpressionador@gmai.com")
pyautogui.press("tab") 
pyautogui.write("sua senha")
pyautogui.press("tab") 
pyautogui.press("enter")

time.sleep(3) 

# Passo 3: Abrir a base de dados
tabela = pd.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar produtos
for linha in tabela.index:
    # ATENÇÃO: Use o auxiliar.py para pegar SEU x e y do primeiro campo (Código)
    pyautogui.click(x=682, y=301) 
    
    # Preencher os campos
    # Dica: str() converte para texto para o write não dar erro
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
        
    pyautogui.press("tab") # Passar para o botão enviar
    pyautogui.press("enter") # Apertar enviar

    # Passo 5: Voltar ao topo
    # scroll positivo sobe a tela, negativo desce
    pyautogui.scroll(5000) 
    # Pequena pausa para garantir que o scroll terminou antes de clicar de novo
    time.sleep(0.5)