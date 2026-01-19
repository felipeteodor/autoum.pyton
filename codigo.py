import pyautogui
import time

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# pyautogui.click (clica)
# pyautogui.write (Escreve texto)
# pyautogui.press (aperta tecla)
# pyautogui.hotkey (faz atalho)

pyautogui.press ("win")
pyautogui.write ("chrome")
pyautogui.press ("enter")

pyautogui.write (link)
pyautogui.press ("enter")
time.sleep(1)

pyautogui.click(x=771, y=408)

pyautogui.write("testeemail@gmail.com")
pyautogui.press("tab")
pyautogui.write("12345678")
pyautogui.press("tab")
pyautogui.press("enter")

#OK no anuncio
time.sleep(1.5)
pyautogui.click(x=970, y=365)

import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

time.sleep(1)

for linha in tabela.index:
    #Produto
    pyautogui.click (x=575, y=297)
    codigo = str(tabela.loc [linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc [linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc [linha, "tipo"])
    pyautogui.write (tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc [linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preco_unitario
    preco = str(tabela.loc [linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc [linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(tabela.loc [linha, "obs"])
    pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter") 
    pyautogui.scroll(5000) #rolar pra cima

