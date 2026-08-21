"""
STZ LAUNCHER - Mega Drive Launcher
Launcher com interface gráfica usando as imagens do Figma
Suporta redimensionamento e modo tela cheia
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import os
import json
from PIL import Image, ImageTk

# ═══════════════════════════════════════════════════════════════
# ARQUIVO DE CONFIGURAÇÃO
# ═══════════════════════════════════════════════════════════════

CONFIG_FILE = "launcher_config.json"

class ConfigManager:
    """Gerencia as configurações do launcher"""

    def __init__(self):
        self.config_path = CONFIG_FILE
        self.config = self.carregar_config()

    def carregar_config(self):
        """Carrega as configurações do arquivo JSON"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def salvar_config(self):
        """Salva as configurações no arquivo JSON"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            return True
        except:
            return False

    def get(self, key, default=None):
        """Obtém uma configuração"""
        return self.config.get(key, default)

    def set(self, key, value):
        """Define uma configuração"""
        self.config[key] = value
        return self.salvar_config()


class STZLauncher:
    """Launcher principal com interface gráfica"""

    def __init__(self, root):
        self.root = root
        self.root.title("STZ LAUNCHER - MEGA DRIVE LAUNCHER")

        # Configurações de janela
        self.largura = 1024
        self.altura = 430
        self.largura_min = 800
        self.altura_min = 400

        # Centralizar janela
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - self.largura) // 2
        y = (screen_height - self.altura) // 2

        self.root.geometry(f"{self.largura}x{self.altura}+{x}+{y}")
        
        # PERMITIR REDIMENSIONAMENTO
        self.root.resizable(True, True)
        self.root.minsize(self.largura_min, self.altura_min)

        # Variável para tela cheia
        self.is_fullscreen = False

        # Bind teclas para tela cheia
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)
        self.root.bind("<Configure>", self.on_resize)

        # Gerenciador de configurações
        self.config = ConfigManager()

        # Carregar imagens
        self.imagens = {}
        self.carregar_imagens()

        # Criar a interface
        self.criar_interface()

        # Verificar primeira execução
        self.verificar_primeira_execucao()

    def toggle_fullscreen(self, event=None):
        """Alterna entre modo tela cheia e janela normal"""
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)
        return "break"

    def exit_fullscreen(self, event=None):
        """Sai do modo tela cheia"""
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.root.attributes("-fullscreen", False)
        return "break"

    def on_resize(self, event=None):
        """Callback quando a janela é redimensionada"""
        if event and event.widget == self.root:
            # Atualizar elementos da interface se necessário
            pass

    def carregar_imagens(self):
        """Carrega as imagens do Figma"""
        # Diretório das imagens
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Lista de imagens disponíveis
        imagens_disponiveis = {
            'launcher': 'Sonic the Hedgehog 2 - Launcher Editável.png',
            'logo': 'STZ LAUNCHER.png'
        }

        for chave, nome_arquivo in imagens_disponiveis.items():
            caminho = os.path.join(base_dir, nome_arquivo)
            if os.path.exists(caminho):
                try:
                    img = Image.open(caminho)
                    self.imagens[chave] = img
                    print(f"✓ Imagem carregada: {nome_arquivo}")
                except Exception as e:
                    print(f"✗ Erro ao carregar {nome_arquivo}: {e}")
            else:
                print(f"✗ Imagem não encontrada: {caminho}")

    def redimensionar_imagem(self, imagem_pil, largura_max, altura_max, manter_proporcao=True):
        """Redimensiona uma imagem PIL mantendo proporção"""
        if not imagem_pil:
            return None

        if manter_proporcao:
            # Calcular proporção
            proporcao = min(largura_max / imagem_pil.width, altura_max / imagem_pil.height)
            nova_largura = int(imagem_pil.width * proporcao)
            nova_altura = int(imagem_pil.height * proporcao)
        else:
            nova_largura = largura_max
            nova_altura = altura_max

        imagem_redimensionada = imagem_pil.resize((nova_largura, nova_altura), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(imagem_redimensionada)

    def verificar_primeira_execucao(self):
        """Verifica se é a primeira vez que o launcher está sendo executado"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        if not emulador_path or not rom_path:
            self.root.after(500, self.mostrar_assistente_configuracao)

    def mostrar_assistente_configuracao(self):
        """Mostra assistente de configuração inicial"""
        resposta = messagebox.showinfo(
            "🎮 Bem-vindo ao STZ Launcher!",
            "Primeira execução detectada!\n\n"
            "Vamos configurar o launcher em 2 passos simples:\n\n"
            "1️⃣ Selecionar o EMULADOR\n"
            "2️⃣ Selecionar a ROM do jogo\n\n"
            "Clique em OK para começar!"
        )

        self.selecionar_emulador_primeira_vez()

    def selecionar_emulador_primeira_vez(self):
        """Guia o usuário para selecionar o emulador pela primeira vez"""
        messagebox.showinfo(
            "Passo 1: Selecionar Emulador 🎮",
            "Agora você precisa selecionar o executável do seu emulador.\n\n"
            "Emuladores compatíveis:\n"
            "• Kega Fusion (Fusion.exe)\n"
            "• RetroArch (retroarch.exe)\n"
            "• Gens (gens.exe)\n"
            "• Genesis Plus GX\n"
            "• Qualquer emulador Genesis/Mega Drive\n\n"
            "Clique em OK para selecionar o arquivo .exe do emulador."
        )

        if self.selecionar_emulador():
            self.selecionar_rom_primeira_vez()
        else:
            messagebox.showwarning(
                "Configuração Incompleta",
                "Você pode configurar o emulador depois clicando em:\n"
                "'CONFIGURAÇÕES'"
            )

    def selecionar_rom_primeira_vez(self):
        """Guia o usuário para selecionar a ROM pela primeira vez"""
        messagebox.showinfo(
            "Passo 2: Selecionar ROM 💿",
            "Agora selecione o arquivo ROM do jogo.\n\n"
            "Formatos aceitos:\n"
            "• .bin\n"
            "• .gen\n"
            "• .md\n"
            "• .smd\n\n"
            "Clique em OK para selecionar a ROM."
        )

        if self.selecionar_rom():
            messagebox.showinfo(
                "✅ Configuração Completa!",
                "Tudo pronto! 🎉\n\n"
                "Agora você pode clicar em 'JOGAR' para iniciar o jogo!\n\n"
                "Dicas:\n"
                "• Pressione F11 para tela cheia\n"
                "• Pressione ESC para sair da tela cheia\n"
                "• Você pode redimensionar a janela livremente"
            )

    def criar_interface(self):
        """Cria todos os elementos da interface gráfica"""
        
        # Configurar cor de fundo
        self.root.configure(bg='#1a1a2e')

        # Canvas principal para a imagem de fundo
        self.canvas = tk.Canvas(self.root, highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)

        # Frame principal sobreposto
        self.frame_principal = tk.Frame(self.canvas, bg='#1a1a2e')
        self.canvas_frame = self.canvas.create_window(0, 0, anchor='nw', window=self.frame_principal)

        # Configurar a imagem de fundo se disponível
        if 'launcher' in self.imagens:
            self.atualizar_background()

        # Logo no topo
        if 'logo' in self.imagens:
            logo_img = self.redimensionar_imagem(self.imagens['logo'], 400, 80)
            if logo_img:
                self.logo_label = tk.Label(self.frame_principal, image=logo_img, bg='#1a1a2e')
                self.logo_label.image = logo_img
                self.logo_label.pack(pady=(20, 10))
        else:
            # Título texto se não houver logo
            titulo = tk.Label(
                self.frame_principal,
                text="STZ LAUNCHER",
                font=("Arial Black", 28, "bold"),
                fg="#00d4ff",
                bg='#1a1a2e'
            )
            titulo.pack(pady=(20, 5))

        # Subtítulo
        subtitulo = tk.Label(
            self.frame_principal,
            text="MEGA DRIVE LAUNCHER",
            font=("Arial", 12),
            fg="#ffffff",
            bg='#1a1a2e'
        )
        subtitulo.pack(pady=(0, 20))

        # Frame de status
        frame_status = tk.Frame(self.frame_principal, bg='#1a1a2e')
        frame_status.pack(pady=(0, 20), padx=40, fill='x')

        # Status do Emulador
        self.label_status_emulador = tk.Label(
            frame_status,
            text=self.obter_status_emulador(),
            font=("Arial", 10),
            fg="#ffffff",
            bg="#16213e",
            relief='flat',
            padx=15,
            pady=8,
            anchor='w'
        )
        self.label_status_emulador.pack(pady=5, fill='x')

        # Status da ROM
        self.label_status_rom = tk.Label(
            frame_status,
            text=self.obter_status_rom(),
            font=("Arial", 10),
            fg="#ffffff",
            bg="#16213e",
            relief='flat',
            padx=15,
            pady=8,
            anchor='w'
        )
        self.label_status_rom.pack(pady=5, fill='x')

        # Frame para os botões
        frame_botoes = tk.Frame(self.frame_principal, bg='#1a1a2e')
        frame_botoes.pack(expand=True, pady=20)

        # Botão Jogar
        self.btn_jogar = tk.Button(
            frame_botoes,
            text="JOGAR",
            font=("Arial", 18, "bold"),
            bg="#00d4ff",
            fg="#0f3460",
            activebackground="#00ff88",
            activeforeground="#0f3460",
            width=20,
            height=2,
            cursor="hand2",
            relief='flat',
            command=self.iniciar_jogo
        )
        self.btn_jogar.pack(pady=10)

        # Botão Configurações
        self.btn_config = tk.Button(
            frame_botoes,
            text="CONFIGURAÇÕES",
            font=("Arial", 12),
            bg="#16213e",
            fg="#ffffff",
            activebackground="#533483",
            activeforeground="#ffffff",
            width=20,
            height=1,
            cursor="hand2",
            relief='flat',
            command=self.abrir_configuracoes
        )
        self.btn_config.pack(pady=5)

        # Botão Sair
        self.btn_sair = tk.Button(
            frame_botoes,
            text="SAIR",
            font=("Arial", 11),
            bg="#e94560",
            fg="#ffffff",
            activebackground="#c23b52",
            activeforeground="#ffffff",
            width=20,
            height=1,
            cursor="hand2",
            relief='flat',
            command=self.root.quit
        )
        self.btn_sair.pack(pady=(15, 0))

        # Rodapé com informações
        rodape = tk.Label(
            self.frame_principal,
            text="© SEGA 1992 | Launcher Configurável | F11: Tela Cheia | ESC: Sair Tela Cheia",
            font=("Arial", 8),
            fg="#8892b0",
            bg='#1a1a2e'
        )
        rodape.pack(side='bottom', pady=(20, 10))

        # Bind de redimensionamento para atualizar background
        self.root.bind('<Configure>', self.on_window_configure)

    def on_window_configure(self, event=None):
        """Atualiza o layout quando a janela é redimensionada"""
        if event and event.widget == self.root:
            self.atualizar_background()

    def atualizar_background(self):
        """Atualiza a imagem de fundo quando a janela é redimensionada"""
        if 'launcher' in self.imagens:
            largura = self.root.winfo_width()
            altura = self.root.winfo_height()
            
            if largura > 1 and altura > 1:  # Verificar se tem dimensões válidas
                try:
                    bg_img = self.redimensionar_imagem(
                        self.imagens['launcher'], 
                        largura, 
                        altura, 
                        manter_proporcao=False
                    )
                    if bg_img:
                        self.canvas.config(width=largura, height=altura)
                        self.canvas.create_image(0, 0, anchor='nw', image=bg_img)
                        self.canvas.image = bg_img
                        # Atualizar frame principal
                        self.canvas.coords(self.canvas_frame, 0, 0)
                except Exception as e:
                    print(f"Erro ao atualizar background: {e}")

    def obter_status_emulador(self):
        """Retorna o status atual do emulador"""
        emulador_path = self.config.get('emulador_path')

        if not emulador_path:
            return "⚠ Emulador não configurado"
        elif not os.path.exists(emulador_path):
            return "✗ Emulador não encontrado no caminho salvo"
        else:
            nome_arquivo = os.path.basename(emulador_path)
            return f"✓ Emulador: {nome_arquivo}"

    def obter_status_rom(self):
        """Retorna o status atual da ROM"""
        rom_path = self.config.get('rom_path')

        if not rom_path:
            return "⚠ ROM não configurada"
        elif not os.path.exists(rom_path):
            return "✗ ROM não encontrada no caminho salvo"
        else:
            nome_arquivo = os.path.basename(rom_path)
            return f"✓ ROM: {nome_arquivo}"

    def atualizar_status(self):
        """Atualiza os labels de status"""
        self.label_status_emulador.config(text=self.obter_status_emulador())
        self.label_status_rom.config(text=self.obter_status_rom())

    def selecionar_emulador(self):
        """Abre diálogo para o usuário selecionar o emulador"""
        arquivo = filedialog.askopenfilename(
            title="Selecione o executável do Emulador",
            filetypes=[
                ("Executáveis", "*.exe"),
                ("Todos os arquivos", "*.*")
            ],
            initialdir=r"C:\Program Files"
        )

        if arquivo:
            self.config.set('emulador_path', arquivo)
            self.atualizar_status()
            messagebox.showinfo(
                "Emulador Configurado! ✓",
                f"Emulador selecionado com sucesso:\n\n{os.path.basename(arquivo)}"
            )
            return True
        return False

    def selecionar_rom(self):
        """Abre diálogo para o usuário selecionar a ROM"""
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
            self.atualizar_status()
            messagebox.showinfo(
                "ROM Configurada! ✓",
                f"ROM selecionada com sucesso:\n\n{os.path.basename(arquivo)}"
            )
            return True
        return False

    def verificar_configuracao(self):
        """Verifica se emulador e ROM estão configurados"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        if not emulador_path:
            messagebox.showerror(
                "Emulador não configurado",
                "Por favor, configure o emulador primeiro.\n\n"
                "Clique em 'CONFIGURAÇÕES' e depois em\n"
                "'Selecionar Emulador'"
            )
            return False

        if not os.path.exists(emulador_path):
            messagebox.showerror(
                "Emulador não encontrado",
                f"O emulador não foi encontrado no caminho:\n\n{emulador_path}\n\n"
                "Por favor, reconfigure o emulador."
            )
            return False

        if not rom_path:
            messagebox.showerror(
                "ROM não configurada",
                "Por favor, configure a ROM primeiro.\n\n"
                "Clique em 'CONFIGURAÇÕES' e depois em\n"
                "'Selecionar ROM'"
            )
            return False

        if not os.path.exists(rom_path):
            messagebox.showerror(
                "ROM não encontrada",
                f"A ROM não foi encontrada no caminho:\n\n{rom_path}\n\n"
                "Por favor, reconfigure a ROM."
            )
            return False

        return True

    def iniciar_jogo(self):
        """Inicia o jogo com o emulador"""
        if not self.verificar_configuracao():
            return

        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        try:
            self.btn_jogar.config(state='disabled', text="INICIANDO...")
            self.root.update()

            subprocess.Popen(
                [emulador_path, rom_path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            messagebox.showinfo(
                "Jogo Iniciado! 🎮",
                "O jogo foi iniciado com sucesso!\n\n"
                "Divirta-se!"
            )

        except Exception as e:
            messagebox.showerror(
                "Erro ao Iniciar",
                f"Ocorreu um erro ao tentar iniciar o jogo:\n\n{str(e)}\n\n"
                "Verifique se o emulador está configurado corretamente."
            )

        finally:
            self.btn_jogar.config(state='normal', text="JOGAR")

    def abrir_configuracoes(self):
        """Abre uma janela com as configurações atuais"""
        config_window = tk.Toplevel(self.root)
        config_window.title("Configurações")
        config_window.geometry("600x550")
        config_window.resizable(False, False)
        config_window.configure(bg='#1a1a2e')

        # Título
        titulo = tk.Label(
            config_window,
            text="⚙ CONFIGURAÇÕES",
            font=("Arial", 20, "bold"),
            bg='#1a1a2e',
            fg="#00d4ff"
        )
        titulo.pack(pady=20)

        # Frame para informações
        frame_info = tk.Frame(config_window, bg='#1a1a2e')
        frame_info.pack(padx=30, pady=10, fill='both', expand=True)

        # ═══ EMULADOR ═══
        tk.Label(
            frame_info,
            text="🎮 Emulador:",
            font=("Arial", 13, "bold"),
            bg='#1a1a2e',
            fg="#ffffff",
            anchor='w'
        ).pack(fill='x', pady=(10, 5))

        emulador_path = self.config.get('emulador_path', 'Não configurado')
        emulador_text = tk.Text(
            frame_info,
            height=2,
            font=("Courier", 9),
            wrap='word',
            bg="#16213e",
            fg="#ffffff",
            relief='flat'
        )
        emulador_text.insert('1.0', emulador_path)
        emulador_text.config(state='disabled')
        emulador_text.pack(fill='x', pady=(0, 5))

        emulador_existe = emulador_path != 'Não configurado' and os.path.exists(emulador_path)
        status_emulador = tk.Label(
            frame_info,
            text=f"Status: {'✓ Encontrado' if emulador_existe else '✗ Não encontrado'}",
            font=("Arial", 10),
            bg='#1a1a2e',
            fg="#00ff88" if emulador_existe else "#e94560",
            anchor='w'
        )
        status_emulador.pack(fill='x', pady=(0, 5))

        btn_selecionar_emu = tk.Button(
            frame_info,
            text="📁 Selecionar Emulador",
            font=("Arial", 11),
            bg="#533483",
            fg="#ffffff",
            cursor="hand2",
            relief='flat',
            command=lambda: [self.selecionar_emulador(), config_window.lift()]
        )
        btn_selecionar_emu.pack(pady=(5, 20))

        # ═══ ROM ═══
        tk.Label(
            frame_info,
            text="💿 ROM do Jogo:",
            font=("Arial", 13, "bold"),
            bg='#1a1a2e',
            fg="#ffffff",
            anchor='w'
        ).pack(fill='x', pady=(10, 5))

        rom_path = self.config.get('rom_path', 'Não configurada')
        rom_text = tk.Text(
            frame_info,
            height=2,
            font=("Courier", 9),
            wrap='word',
            bg="#16213e",
            fg="#ffffff",
            relief='flat'
        )
        rom_text.insert('1.0', rom_path)
        rom_text.config(state='disabled')
        rom_text.pack(fill='x', pady=(0, 5))

        rom_existe = rom_path != 'Não configurada' and os.path.exists(rom_path)
        status_rom = tk.Label(
            frame_info,
            text=f"Status: {'✓ Encontrada' if rom_existe else '✗ Não encontrada'}",
            font=("Arial", 10),
            bg='#1a1a2e',
            fg="#00ff88" if rom_existe else "#e94560",
            anchor='w'
        )
        status_rom.pack(fill='x', pady=(0, 5))

        btn_selecionar_rom = tk.Button(
            frame_info,
            text="📁 Selecionar ROM",
            font=("Arial", 11),
            bg="#533483",
            fg="#ffffff",
            cursor="hand2",
            relief='flat',
            command=lambda: [self.selecionar_rom(), config_window.lift()]
        )
        btn_selecionar_rom.pack(pady=(5, 20))

        # Informação sobre emuladores compatíveis
        frame_dicas = tk.Frame(frame_info, bg="#16213e", relief='flat')
        frame_dicas.pack(fill='x', pady=(10, 0))

        tk.Label(
            frame_dicas,
            text="💡 Emuladores Compatíveis:",
            font=("Arial", 10, "bold"),
            bg="#16213e",
            fg="#00d4ff",
            anchor='w'
        ).pack(fill='x', padx=15, pady=(10, 5))

        tk.Label(
            frame_dicas,
            text="• Kega Fusion (Recomendado)\n• RetroArch\n• Gens\n• Genesis Plus GX",
            font=("Arial", 9),
            bg="#16213e",
            fg="#8892b0",
            justify='left',
            anchor='w'
        ).pack(fill='x', padx=15, pady=(0, 10))

        # Botão fechar
        btn_fechar = tk.Button(
            config_window,
            text="✓ Fechar",
            font=("Arial", 12, "bold"),
            bg="#00d4ff",
            fg="#0f3460",
            width=15,
            cursor="hand2",
            relief='flat',
            command=config_window.destroy
        )
        btn_fechar.pack(pady=20)


def main():
    """Função principal que inicia o launcher"""
    root = tk.Tk()
    app = STZLauncher(root)
    root.mainloop()


if __name__ == "__main__":
    main()
