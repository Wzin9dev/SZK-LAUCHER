"""
Helper para mapear as posições dos botões nas imagens do Figma
Execute este arquivo, clique nos cantos dos botões e copie as coordenadas
"""

import tkinter as tk
from PIL import Image, ImageTk
import os

class MapeadorBotoes:
    def __init__(self, root):
        self.root = root
        self.root.title("Mapeador de Botões - STZ Launcher")
        
        # Qual imagem mapear
        self.imagem_atual = "inicial"  # "inicial" ou "config"
        
        # Carregar imagem
        base_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(base_dir, "Sonic the Hedgehog 2 - Launcher Editável.png")
        
        if os.path.exists(img_path):
            self.img_original = Image.open(img_path)
            self.img_tk = ImageTk.PhotoImage(self.img_original)
            
            # Canvas
            self.canvas = tk.Canvas(
                root, 
                width=self.img_original.width, 
                height=self.img_original.height
            )
            self.canvas.pack()
            
            # Mostrar imagem
            self.canvas.create_image(0, 0, anchor='nw', image=self.img_tk)
            
            # Bind de clique
            self.canvas.bind("<Button-1>", self.on_click)
            
            # Label para mostrar coordenadas
            self.label_info = tk.Label(
                root,
                text="Clique nos cantos dos botões. Coordenadas aparecerão aqui e no console.",
                font=("Arial", 10),
                bg="yellow",
                fg="black"
            )
            self.label_info.pack(fill='x')
            
            # Contador de cliques
            self.cliques = []
            
            print("\n" + "="*60)
            print("MAPEADOR DE BOTÕES - STZ LAUNCHER")
            print("="*60)
            print(f"Imagem carregada: {img_path}")
            print(f"Dimensões: {self.img_original.width}x{self.img_original.height}")
            print("\nInstruções:")
            print("1. Clique no canto SUPERIOR ESQUERDO do botão")
            print("2. Clique no canto INFERIOR DIREITO do botão")
            print("3. Copie as coordenadas que aparecem no console")
            print("4. Repita para cada botão")
            print("\n" + "="*60 + "\n")
            
        else:
            tk.Label(
                root,
                text=f"ERRO: Imagem não encontrada!\n{img_path}",
                fg="red",
                font=("Arial", 12, "bold")
            ).pack(pady=20)
    
    def on_click(self, event):
        x = event.x
        y = event.y
        
        self.cliques.append((x, y))
        
        # Desenhar ponto
        self.canvas.create_oval(
            x-3, y-3, x+3, y+3,
            fill='red',
            outline='white',
            width=2
        )
        
        # Mostrar coordenada
        self.canvas.create_text(
            x, y-10,
            text=f"({x}, {y})",
            fill='yellow',
            font=("Arial", 10, "bold")
        )
        
        print(f"Clique #{len(self.cliques)}: x={x}, y={y}")
        
        # A cada 2 cliques, mostrar código do botão
        if len(self.cliques) % 2 == 0:
            x1, y1 = self.cliques[-2]
            x2, y2 = self.cliques[-1]
            
            print("\n" + "-"*60)
            print("CÓDIGO DO BOTÃO:")
            print("-"*60)
            print(f"btn_x1 = int({x1} * prop_x)")
            print(f"btn_y1 = int({y1} * prop_y)")
            print(f"btn_x2 = int({x2} * prop_x)")
            print(f"btn_y2 = int({y2} * prop_y)")
            print("-"*60 + "\n")
            
            # Desenhar retângulo
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline='lime',
                width=3
            )
        
        # Atualizar label
        self.label_info.config(
            text=f"Último clique: ({x}, {y}) | Total de cliques: {len(self.cliques)}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = MapeadorBotoes(root)
    root.mainloop()
