import tkinter as tk
import time
import threading

# Função de animação do texto
def animar_texto():
    my_string = "PROGRAMAÇÃO"
    x = 0
    texto_exibido = ""

    # Fase 1: crescendo
    for i in my_string:
        x += 1
        texto_exibido = my_string[0:x]
        label_texto.config(text=texto_exibido)
        time.sleep(0.2)

    # Fase 2: decrescendo
    for i in my_string:
        x -= 1
        texto_exibido = my_string[0:x]
        label_texto.config(text=texto_exibido)
        time.sleep(0.2)

# Função para iniciar a animação em thread separada
def iniciar_animacao():
    threading.Thread(target=animar_texto, daemon=True).start()

# Criando janela principal
janela = tk.Tk()
janela.title("Animação de Texto")
janela.geometry("400x300")
janela.configure(bg="#1e1e2f")  # Fundo escuro elegante

# Título
titulo = tk.Label(janela, text="📌 String com letras graduais", font=("Helvetica", 16, "bold"), bg="#1e1e2f", fg="#ffcc00")
titulo.pack(pady=20)

# Label para mostrar texto animado
label_texto = tk.Label(janela, text="", font=("Courier", 24, "bold"), bg="#1e1e2f", fg="#00ffcc")
label_texto.pack(pady=20)

# Botão para iniciar animação
botao = tk.Button(janela, text="Iniciar", font=("Helvetica", 14, "bold"), bg="#00cc66", fg="white", command=iniciar_animacao)
botao.pack(pady=20)

# Rodar interface
janela.mainloop()
