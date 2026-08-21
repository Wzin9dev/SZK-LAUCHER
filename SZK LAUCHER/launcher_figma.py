"""
STZ LAUNCHER - Interface baseada nas imagens do Figma
As imagens do Figma são a UI completa - botões são áreas clicáveis sobre as imagens
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import os
import json
from PIL import Image, ImageTk

CONFIG_FILE = "launcher_config.json"

class ConfigManager:
    """Gerencia as configurações do launcher"""

    def __init__(self):
        self.config_path = CONFIG_FILE
        self.config = self.carregar_config()

    def carregar_config(self):
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def salvar_config(self):
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            return True
        except:
            return False

    def get(self, key, default=None):
        return self.config.get(key, default)

    def set(self, key, value):
        self.config[key] = value
        return self.salvar_config()


class STZLauncherFigma:
    """Launcher com interface baseada nas imagens do Figma"""

    def __init__(self, root):
        self.root = root
        self.root.title("STZ LAUNCHER")

        # Dimensões baseadas nas imagens do Figma
        self.largura = 1024
        self.altura = 768
        self.largura_min = 800
        self.altura_min = 600

        # Centralizar janela
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - self.largura) // 2
        y = (screen_height - self.altura) // 2

        self.root.geometry(f"{self.largura}x{self.altura}+{x}+{y}")
        self.root.resizable(True, True)
        self.root.minsize(self.largura_min, self.altura_min)

        # Tela cheia
        self.is_fullscreen = False
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

        # Config
        self.config = ConfigManager()

        # Variável para controlar qual tela está ativa
        self.tela_atual = "inicial"  # "inicial" ou "config"

        # Carregar imagens
        self.imagens = {}
        self.imagens_tk = {}
        self.carregar_imagens()

        # Canvas principal
        self.canvas = tk.Canvas(self.root, highlightthickness=0, bg='#1a1a2e')
        self.canvas.pack(fill='both', expand=True)

        # Bind de redimensionamento
        self.root.bind('<Configure>', self.on_resize)

        # Criar a tela inicial
        self.mostrar_tela_inicial()

        # Verificar primeira execução
        self.verificar_primeira_execucao()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)
        return "break"

    def exit_fullscreen(self, event=None):
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.root.attributes("-fullscreen", False)
        return "break"

    def carregar_imagens(self):
        """Carrega as imagens do Figma"""
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Mapeamento das imagens
        imagens_map = {
            'tela_inicial': 'Sonic the Hedgehog 2 - Launcher Editável.png',
            'tela_config': 'Sonic the Hedgehog 2 - Launcher Editável.png',  # Mesma imagem por enquanto
        }

        for chave, nome_arquivo in imagens_map.items():
            caminho = os.path.join(base_dir, nome_arquivo)
            if os.path.exists(caminho):
                try:
                    img = Image.open(caminho)
                    self.imagens[chave] = img
                    print(f"✓ Imagem carregada: {nome_arquivo} para {chave}")
                except Exception as e:
                    print(f"✗ Erro ao carregar {nome_arquivo}: {e}")

    def redimensionar_para_canvas(self, imagem_pil):
        """Redimensiona imagem para preencher o canvas"""
        if not imagem_pil:
            return None

        largura_canvas = self.canvas.winfo_width()
        altura_canvas = self.canvas.winfo_height()

        if largura_canvas <= 1 or altura_canvas <= 1:
            largura_canvas = self.largura
            altura_canvas = self.altura

        # Redimensionar mantendo aspecto ou esticando
        img_redimensionada = imagem_pil.resize((largura_canvas, altura_canvas), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img_redimensionada)

    def on_resize(self, event=None):
        """Atualiza a tela quando redimensiona"""
        if event and event.widget == self.root:
            if self.tela_atual == "inicial":
                self.mostrar_tela_inicial()
            elif self.tela_atual == "config":
                self.mostrar_tela_configuracoes()

    def limpar_canvas(self):
        """Limpa o canvas"""
        self.canvas.delete("all")

    def mostrar_tela_inicial(self):
        """Mostra a tela inicial com a imagem do Figma"""
        self.tela_atual = "inicial"
        self.limpar_canvas()

        # Desenhar a imagem de fundo
        if 'tela_inicial' in self.imagens:
            img_tk = self.redimensionar_para_canvas(self.imagens['tela_inicial'])
            if img_tk:
                self.canvas.create_image(0, 0, anchor='nw', image=img_tk, tags="background")
                self.canvas.image = img_tk

        # Obter dimensões do canvas
        largura = self.canvas.winfo_width()
        altura = self.canvas.winfo_height()
        if largura <= 1:
            largura = self.largura
        if altura <= 1:
            altura = self.altura

        # ══════════════════════════════════════════════════════════
        # POSIÇÕES DOS BOTÕES NA IMAGEM (ajuste conforme seu design)
        # ══════════════════════════════════════════════════════════
        
        # Proporções baseadas em uma tela de 1024x768
        prop_x = largura / 1024
        prop_y = altura / 768

        # Área clicável: BOTÃO JOGAR (centro, parte inferior)
        btn_jogar_x1 = int(312 * prop_x)
        btn_jogar_y1 = int(500 * prop_y)
        btn_jogar_x2 = int(712 * prop_x)
        btn_jogar_y2 = int(580 * prop_y)

        # Área clicável: BOTÃO CONFIGURAÇÕES
        btn_config_x1 = int(312 * prop_x)
        btn_config_y1 = int(600 * prop_y)
        btn_config_x2 = int(712 * prop_x)
        btn_config_y2 = int(660 * prop_y)

        # Área clicável: BOTÃO SAIR
        btn_sair_x1 = int(312 * prop_x)
        btn_sair_y1 = int(680 * prop_y)
        btn_sair_x2 = int(712 * prop_x)
        btn_sair_y2 = int(730 * prop_y)

        # Criar áreas clicáveis invisíveis sobre a imagem
        # JOGAR
        self.canvas.create_rectangle(
            btn_jogar_x1, btn_jogar_y1, btn_jogar_x2, btn_jogar_y2,
            fill='', outline='', tags="btn_jogar"
        )
        self.canvas.tag_bind("btn_jogar", "<Button-1>", lambda e: self.iniciar_jogo())
        self.canvas.tag_bind("btn_jogar", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_jogar", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # CONFIGURAÇÕES
        self.canvas.create_rectangle(
            btn_config_x1, btn_config_y1, btn_config_x2, btn_config_y2,
            fill='', outline='', tags="btn_config"
        )
        self.canvas.tag_bind("btn_config", "<Button-1>", lambda e: self.mostrar_tela_configuracoes())
        self.canvas.tag_bind("btn_config", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_config", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # SAIR
        self.canvas.create_rectangle(
            btn_sair_x1, btn_sair_y1, btn_sair_x2, btn_sair_y2,
            fill='', outline='', tags="btn_sair"
        )
        self.canvas.tag_bind("btn_sair", "<Button-1>", lambda e: self.root.quit())
        self.canvas.tag_bind("btn_sair", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_sair", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # Exibir status (textos sobre a imagem)
        self.desenhar_status_inicial(largura, altura, prop_x, prop_y)

    def desenhar_status_inicial(self, largura, altura, prop_x, prop_y):
        """Desenha os textos de status sobre a imagem"""
        
        # Status do Emulador (ajuste posição conforme seu design)
        status_emu_x = int(512 * prop_x)
        status_emu_y = int(350 * prop_y)
        
        status_emulador = self.obter_status_emulador()
        self.canvas.create_text(
            status_emu_x, status_emu_y,
            text=status_emulador,
            font=("Arial", int(12 * prop_y), "bold"),
            fill="#00ff88" if "✓" in status_emulador else "#ff4444",
            tags="status"
        )

        # Status da ROM
        status_rom_x = int(512 * prop_x)
        status_rom_y = int(390 * prop_y)
        
        status_rom = self.obter_status_rom()
        self.canvas.create_text(
            status_rom_x, status_rom_y,
            text=status_rom,
            font=("Arial", int(12 * prop_y), "bold"),
            fill="#00ff88" if "✓" in status_rom else "#ff4444",
            tags="status"
        )

    def mostrar_tela_configuracoes(self):
        """Mostra a tela de configurações com a segunda imagem do Figma"""
        self.tela_atual = "config"
        self.limpar_canvas()

        # Desenhar a imagem de fundo (usar a segunda imagem do Figma)
        if 'tela_config' in self.imagens:
            img_tk = self.redimensionar_para_canvas(self.imagens['tela_config'])
            if img_tk:
                self.canvas.create_image(0, 0, anchor='nw', image=img_tk, tags="background")
                self.canvas.image = img_tk

        # Obter dimensões
        largura = self.canvas.winfo_width()
        altura = self.canvas.winfo_height()
        if largura <= 1:
            largura = self.largura
        if altura <= 1:
            altura = self.altura

        prop_x = largura / 1024
        prop_y = altura / 768

        # ══════════════════════════════════════════════════════════
        # POSIÇÕES DOS BOTÕES NA TELA DE CONFIGURAÇÕES
        # ══════════════════════════════════════════════════════════

        # Botão: SELECIONAR EMULADOR
        btn_sel_emu_x1 = int(200 * prop_x)
        btn_sel_emu_y1 = int(300 * prop_y)
        btn_sel_emu_x2 = int(500 * prop_x)
        btn_sel_emu_y2 = int(360 * prop_y)

        # Botão: SELECIONAR ROM
        btn_sel_rom_x1 = int(524 * prop_x)
        btn_sel_rom_y1 = int(300 * prop_y)
        btn_sel_rom_x2 = int(824 * prop_x)
        btn_sel_rom_y2 = int(360 * prop_y)

        # Botão: VOLTAR
        btn_voltar_x1 = int(362 * prop_x)
        btn_voltar_y1 = int(680 * prop_y)
        btn_voltar_x2 = int(662 * prop_x)
        btn_voltar_y2 = int(730 * prop_y)

        # SELECIONAR EMULADOR
        self.canvas.create_rectangle(
            btn_sel_emu_x1, btn_sel_emu_y1, btn_sel_emu_x2, btn_sel_emu_y2,
            fill='', outline='', tags="btn_sel_emu"
        )
        self.canvas.tag_bind("btn_sel_emu", "<Button-1>", lambda e: self.selecionar_emulador())
        self.canvas.tag_bind("btn_sel_emu", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_sel_emu", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # SELECIONAR ROM
        self.canvas.create_rectangle(
            btn_sel_rom_x1, btn_sel_rom_y1, btn_sel_rom_x2, btn_sel_rom_y2,
            fill='', outline='', tags="btn_sel_rom"
        )
        self.canvas.tag_bind("btn_sel_rom", "<Button-1>", lambda e: self.selecionar_rom())
        self.canvas.tag_bind("btn_sel_rom", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_sel_rom", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # VOLTAR
        self.canvas.create_rectangle(
            btn_voltar_x1, btn_voltar_y1, btn_voltar_x2, btn_voltar_y2,
            fill='', outline='', tags="btn_voltar"
        )
        self.canvas.tag_bind("btn_voltar", "<Button-1>", lambda e: self.mostrar_tela_inicial())
        self.canvas.tag_bind("btn_voltar", "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind("btn_voltar", "<Leave>", lambda e: self.canvas.config(cursor=""))

        # Exibir informações de configuração
        self.desenhar_info_configuracoes(largura, altura, prop_x, prop_y)

    def desenhar_info_configuracoes(self, largura, altura, prop_x, prop_y):
        """Desenha as informações de configuração sobre a imagem"""
        
        # Caminho do Emulador
        emulador_x = int(350 * prop_x)
        emulador_y = int(400 * prop_y)
        
        emulador_path = self.config.get('emulador_path', 'Não configurado')
        emulador_nome = os.path.basename(emulador_path) if emulador_path != 'Não configurado' else 'Não configurado'
        
        self.canvas.create_text(
            emulador_x, emulador_y,
            text=f"Emulador: {emulador_nome}",
            font=("Arial", int(11 * prop_y)),
            fill="#ffffff",
            width=int(800 * prop_x),
            tags="info"
        )

        # Caminho da ROM
        rom_x = int(350 * prop_x)
        rom_y = int(450 * prop_y)
        
        rom_path = self.config.get('rom_path', 'Não configurada')
        rom_nome = os.path.basename(rom_path) if rom_path != 'Não configurada' else 'Não configurada'
        
        self.canvas.create_text(
            rom_x, rom_y,
            text=f"ROM: {rom_nome}",
            font=("Arial", int(11 * prop_y)),
            fill="#ffffff",
            width=int(800 * prop_x),
            tags="info"
        )

    def verificar_primeira_execucao(self):
        """Verifica se é a primeira vez"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        if not emulador_path or not rom_path:
            self.root.after(500, self.mostrar_assistente_configuracao)

    def mostrar_assistente_configuracao(self):
        """Assistente de primeira configuração"""
        resposta = messagebox.showinfo(
            "🎮 Bem-vindo ao STZ Launcher!",
            "Primeira execução detectada!\n\n"
            "Clique em 'CONFIGURAÇÕES' para começar:\n\n"
            "1️⃣ Selecionar o EMULADOR\n"
            "2️⃣ Selecionar a ROM do jogo\n\n"
            "Dica: Pressione F11 para tela cheia!"
        )

    def obter_status_emulador(self):
        """Retorna status do emulador"""
        emulador_path = self.config.get('emulador_path')
        if not emulador_path:
            return "⚠ Emulador não configurado"
        elif not os.path.exists(emulador_path):
            return "✗ Emulador não encontrado"
        else:
            return f"✓ Emulador: {os.path.basename(emulador_path)}"

    def obter_status_rom(self):
        """Retorna status da ROM"""
        rom_path = self.config.get('rom_path')
        if not rom_path:
            return "⚠ ROM não configurada"
        elif not os.path.exists(rom_path):
            return "✗ ROM não encontrada"
        else:
            return f"✓ ROM: {os.path.basename(rom_path)}"

    def selecionar_emulador(self):
        """Selecionar emulador"""
        arquivo = filedialog.askopenfilename(
            title="Selecione o executável do Emulador",
            filetypes=[("Executáveis", "*.exe"), ("Todos os arquivos", "*.*")],
            initialdir=r"C:\Program Files"
        )

        if arquivo:
            self.config.set('emulador_path', arquivo)
            messagebox.showinfo("✓ Configurado", f"Emulador: {os.path.basename(arquivo)}")
            self.mostrar_tela_configuracoes()  # Atualizar tela
            return True
        return False

    def selecionar_rom(self):
        """Selecionar ROM"""
        arquivo = filedialog.askopenfilename(
            title="Selecione a ROM do jogo",
            filetypes=[
                ("ROM Genesis/Mega Drive", "*.bin *.gen *.md *.smd"),
                ("Todos os arquivos", "*.*")
            ],
            initialdir=os.path.expanduser("~")
        )

        if arquivo:
            self.config.set('rom_path', arquivo)
            messagebox.showinfo("✓ Configurada", f"ROM: {os.path.basename(arquivo)}")
            self.mostrar_tela_configuracoes()  # Atualizar tela
            return True
        return False

    def verificar_configuracao(self):
        """Verifica se está tudo configurado"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        if not emulador_path or not os.path.exists(emulador_path):
            messagebox.showerror(
                "Emulador não configurado",
                "Configure o emulador em CONFIGURAÇÕES"
            )
            return False

        if not rom_path or not os.path.exists(rom_path):
            messagebox.showerror(
                "ROM não configurada",
                "Configure a ROM em CONFIGURAÇÕES"
            )
            return False

        return True

    def iniciar_jogo(self):
        """Inicia o jogo"""
        if not self.verificar_configuracao():
            return

        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        try:
            subprocess.Popen(
                [emulador_path, rom_path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            messagebox.showinfo("🎮 Iniciado!", "Jogo iniciado com sucesso!\n\nDivirta-se!")

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao iniciar:\n\n{str(e)}")


def main():
    root = tk.Tk()
    app = STZLauncherFigma(root)
    root.mainloop()


if __name__ == "__main__":
    main()
