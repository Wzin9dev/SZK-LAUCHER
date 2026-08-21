"""
STZ LAUNCHER - Interface Moderna com CustomTkinter
UI bonita, moderna e profissional
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
import subprocess
import os
import json

# Configuração do CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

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


class STZLauncherModerno(ctk.CTk):
    """Launcher com interface moderna"""

    def __init__(self):
        super().__init__()

        # Configurações da janela
        self.title("STZ LAUNCHER")
        self.geometry("900x650")
        self.minsize(800, 600)

        # Centralizar janela
        self.center_window()

        # Config
        self.config = ConfigManager()

        # Cores customizadas
        self.cor_primaria = "#1e40af"
        self.cor_secundaria = "#7c3aed"
        self.cor_sucesso = "#10b981"
        self.cor_perigo = "#ef4444"
        self.cor_warning = "#f59e0b"

        # Criar UI
        self.criar_interface()

        # Verificar primeira execução
        self.verificar_primeira_execucao()

        # Bind para tela cheia
        self.bind("<F11>", self.toggle_fullscreen)
        self.bind("<Escape>", self.exit_fullscreen)
        self.is_fullscreen = False

    def center_window(self):
        """Centraliza a janela na tela"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def toggle_fullscreen(self, event=None):
        """Alterna tela cheia"""
        self.is_fullscreen = not self.is_fullscreen
        self.attributes("-fullscreen", self.is_fullscreen)
        return "break"

    def exit_fullscreen(self, event=None):
        """Sai da tela cheia"""
        if self.is_fullscreen:
            self.is_fullscreen = False
            self.attributes("-fullscreen", False)
        return "break"

    def criar_interface(self):
        """Cria a interface principal"""

        # Frame principal com padding
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # ══════════════════════════════════════════════════════════
        # CABEÇALHO
        # ══════════════════════════════════════════════════════════
        
        header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 30))

        # Título
        titulo = ctk.CTkLabel(
            header_frame,
            text="🎮 STZ LAUNCHER",
            font=ctk.CTkFont(size=42, weight="bold"),
            text_color="#60a5fa"
        )
        titulo.pack()

        # Subtítulo
        subtitulo = ctk.CTkLabel(
            header_frame,
            text="MEGA DRIVE LAUNCHER",
            font=ctk.CTkFont(size=16),
            text_color="#94a3b8"
        )
        subtitulo.pack()

        # ══════════════════════════════════════════════════════════
        # ÁREA DE STATUS
        # ══════════════════════════════════════════════════════════

        status_frame = ctk.CTkFrame(self.main_frame)
        status_frame.pack(fill="x", pady=(0, 20))

        # Label "STATUS"
        status_title = ctk.CTkLabel(
            status_frame,
            text="📊 STATUS DO SISTEMA",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#e2e8f0"
        )
        status_title.pack(pady=(15, 10))

        # Frame interno para os status
        status_inner = ctk.CTkFrame(status_frame, fg_color="#1e293b")
        status_inner.pack(fill="x", padx=20, pady=(0, 15))

        # Status Emulador
        self.emulador_frame = ctk.CTkFrame(status_inner, fg_color="transparent")
        self.emulador_frame.pack(fill="x", pady=10, padx=10)

        self.emulador_icon = ctk.CTkLabel(
            self.emulador_frame,
            text="🎮",
            font=ctk.CTkFont(size=20),
            width=40
        )
        self.emulador_icon.pack(side="left", padx=(0, 10))

        self.emulador_label = ctk.CTkLabel(
            self.emulador_frame,
            text="",
            font=ctk.CTkFont(size=13),
            anchor="w"
        )
        self.emulador_label.pack(side="left", fill="x", expand=True)

        # Status ROM
        self.rom_frame = ctk.CTkFrame(status_inner, fg_color="transparent")
        self.rom_frame.pack(fill="x", pady=10, padx=10)

        self.rom_icon = ctk.CTkLabel(
            self.rom_frame,
            text="💿",
            font=ctk.CTkFont(size=20),
            width=40
        )
        self.rom_icon.pack(side="left", padx=(0, 10))

        self.rom_label = ctk.CTkLabel(
            self.rom_frame,
            text="",
            font=ctk.CTkFont(size=13),
            anchor="w"
        )
        self.rom_label.pack(side="left", fill="x", expand=True)

        # Atualizar status
        self.atualizar_status()

        # ══════════════════════════════════════════════════════════
        # BOTÕES PRINCIPAIS
        # ══════════════════════════════════════════════════════════

        botoes_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        botoes_frame.pack(fill="both", expand=True, pady=20)

        # Botão JOGAR (Grande e destacado)
        self.btn_jogar = ctk.CTkButton(
            botoes_frame,
            text="▶  JOGAR",
            font=ctk.CTkFont(size=24, weight="bold"),
            height=80,
            corner_radius=15,
            fg_color=self.cor_sucesso,
            hover_color="#059669",
            command=self.iniciar_jogo
        )
        self.btn_jogar.pack(fill="x", pady=(0, 15))

        # Frame para botões secundários (lado a lado)
        botoes_secundarios = ctk.CTkFrame(botoes_frame, fg_color="transparent")
        botoes_secundarios.pack(fill="x", pady=(0, 15))

        # Botão CONFIGURAÇÕES
        self.btn_config = ctk.CTkButton(
            botoes_secundarios,
            text="⚙  CONFIGURAÇÕES",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=10,
            fg_color=self.cor_primaria,
            hover_color="#1e3a8a",
            command=self.abrir_configuracoes
        )
        self.btn_config.pack(side="left", fill="x", expand=True, padx=(0, 7))

        # Botão SOBRE
        self.btn_sobre = ctk.CTkButton(
            botoes_secundarios,
            text="ℹ  SOBRE",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=10,
            fg_color=self.cor_secundaria,
            hover_color="#6d28d9",
            command=self.mostrar_sobre
        )
        self.btn_sobre.pack(side="left", fill="x", expand=True, padx=(7, 0))

        # Botão SAIR
        self.btn_sair = ctk.CTkButton(
            botoes_frame,
            text="✕  SAIR",
            font=ctk.CTkFont(size=14),
            height=45,
            corner_radius=10,
            fg_color=self.cor_perigo,
            hover_color="#dc2626",
            command=self.quit
        )
        self.btn_sair.pack(fill="x")

        # ══════════════════════════════════════════════════════════
        # RODAPÉ
        # ══════════════════════════════════════════════════════════

        footer = ctk.CTkLabel(
            self.main_frame,
            text="© SEGA 1992 | Launcher Configurável | F11: Tela Cheia | ESC: Sair",
            font=ctk.CTkFont(size=10),
            text_color="#64748b"
        )
        footer.pack(side="bottom", pady=(20, 0))

    def atualizar_status(self):
        """Atualiza os labels de status"""
        # Status Emulador
        emulador_path = self.config.get('emulador_path')
        if not emulador_path:
            self.emulador_label.configure(
                text="⚠ Emulador não configurado",
                text_color=self.cor_warning
            )
        elif not os.path.exists(emulador_path):
            self.emulador_label.configure(
                text="✗ Emulador não encontrado",
                text_color=self.cor_perigo
            )
        else:
            self.emulador_label.configure(
                text=f"✓ Emulador: {os.path.basename(emulador_path)}",
                text_color=self.cor_sucesso
            )

        # Status ROM
        rom_path = self.config.get('rom_path')
        if not rom_path:
            self.rom_label.configure(
                text="⚠ ROM não configurada",
                text_color=self.cor_warning
            )
        elif not os.path.exists(rom_path):
            self.rom_label.configure(
                text="✗ ROM não encontrada",
                text_color=self.cor_perigo
            )
        else:
            self.rom_label.configure(
                text=f"✓ ROM: {os.path.basename(rom_path)}",
                text_color=self.cor_sucesso
            )

    def verificar_primeira_execucao(self):
        """Verifica primeira execução"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        if not emulador_path or not rom_path:
            self.after(500, self.mostrar_assistente)

    def mostrar_assistente(self):
        """Mostra assistente de configuração"""
        dialog = ctk.CTkInputDialog(
            text="Primeira execução detectada!\n\n"
                 "Configure o emulador e a ROM em:\n"
                 "⚙ CONFIGURAÇÕES\n\n"
                 "Pressione OK para continuar",
            title="🎮 Bem-vindo!"
        )

    def iniciar_jogo(self):
        """Inicia o jogo"""
        emulador_path = self.config.get('emulador_path')
        rom_path = self.config.get('rom_path')

        # Validações
        if not emulador_path or not os.path.exists(emulador_path):
            messagebox.showerror(
                "Erro",
                "Emulador não configurado ou não encontrado!\n\n"
                "Configure em: ⚙ CONFIGURAÇÕES"
            )
            return

        if not rom_path or not os.path.exists(rom_path):
            messagebox.showerror(
                "Erro",
                "ROM não configurada ou não encontrada!\n\n"
                "Configure em: ⚙ CONFIGURAÇÕES"
            )
            return

        try:
            # Desabilitar botão temporariamente
            self.btn_jogar.configure(state="disabled", text="⏳ INICIANDO...")
            self.update()

            # Iniciar emulador
            subprocess.Popen(
                [emulador_path, rom_path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            messagebox.showinfo(
                "✓ Sucesso",
                "Jogo iniciado com sucesso!\n\n🎮 Divirta-se!"
            )

        except Exception as e:
            messagebox.showerror(
                "Erro ao Iniciar",
                f"Erro ao iniciar o jogo:\n\n{str(e)}"
            )

        finally:
            self.btn_jogar.configure(state="normal", text="▶  JOGAR")

    def abrir_configuracoes(self):
        """Abre janela de configurações"""
        ConfigWindow(self)

    def mostrar_sobre(self):
        """Mostra informações sobre"""
        messagebox.showinfo(
            "Sobre - STZ Launcher",
            "🎮 STZ LAUNCHER v1.0\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Launcher moderno para jogos\n"
            "Mega Drive / Genesis\n\n"
            "✨ Recursos:\n"
            "• Interface moderna\n"
            "• Configuração fácil\n"
            "• Redimensionável\n"
            "• Modo tela cheia (F11)\n\n"
            "© 2024 - Desenvolvido com ❤️"
        )


class ConfigWindow(ctk.CTkToplevel):
    """Janela de configurações"""

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent
        self.config = parent.config

        # Configurações da janela
        self.title("⚙ Configurações")
        self.geometry("700x600")
        self.resizable(False, False)

        # Centralizar
        self.center_window()

        # Criar interface
        self.criar_interface()

        # Manter no topo
        self.transient(parent)
        self.grab_set()

    def center_window(self):
        """Centraliza a janela"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def criar_interface(self):
        """Cria a interface de configurações"""

        # Frame principal
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=30, pady=30)

        # Título
        titulo = ctk.CTkLabel(
            main_frame,
            text="⚙ CONFIGURAÇÕES",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#60a5fa"
        )
        titulo.pack(pady=(0, 30))

        # ══════════════════════════════════════════════════════════
        # EMULADOR
        # ══════════════════════════════════════════════════════════

        emu_frame = ctk.CTkFrame(main_frame)
        emu_frame.pack(fill="x", pady=(0, 20))

        emu_title = ctk.CTkLabel(
            emu_frame,
            text="🎮 EMULADOR",
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w"
        )
        emu_title.pack(fill="x", padx=20, pady=(15, 10))

        # Caminho do emulador
        emulador_path = self.config.get('emulador_path', 'Não configurado')
        self.emu_path_label = ctk.CTkLabel(
            emu_frame,
            text=emulador_path,
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="#94a3b8"
        )
        self.emu_path_label.pack(fill="x", padx=20, pady=(0, 5))

        # Status
        emu_existe = emulador_path != 'Não configurado' and os.path.exists(emulador_path)
        self.emu_status = ctk.CTkLabel(
            emu_frame,
            text=f"{'✓ Encontrado' if emu_existe else '✗ Não encontrado'}",
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="#10b981" if emu_existe else "#ef4444"
        )
        self.emu_status.pack(fill="x", padx=20, pady=(0, 10))

        # Botão selecionar
        btn_sel_emu = ctk.CTkButton(
            emu_frame,
            text="📁 Selecionar Emulador",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.selecionar_emulador
        )
        btn_sel_emu.pack(fill="x", padx=20, pady=(0, 15))

        # ══════════════════════════════════════════════════════════
        # ROM
        # ══════════════════════════════════════════════════════════

        rom_frame = ctk.CTkFrame(main_frame)
        rom_frame.pack(fill="x", pady=(0, 20))

        rom_title = ctk.CTkLabel(
            rom_frame,
            text="💿 ROM DO JOGO",
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w"
        )
        rom_title.pack(fill="x", padx=20, pady=(15, 10))

        # Caminho da ROM
        rom_path = self.config.get('rom_path', 'Não configurada')
        self.rom_path_label = ctk.CTkLabel(
            rom_frame,
            text=rom_path,
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="#94a3b8"
        )
        self.rom_path_label.pack(fill="x", padx=20, pady=(0, 5))

        # Status
        rom_existe = rom_path != 'Não configurada' and os.path.exists(rom_path)
        self.rom_status = ctk.CTkLabel(
            rom_frame,
            text=f"{'✓ Encontrada' if rom_existe else '✗ Não encontrada'}",
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="#10b981" if rom_existe else "#ef4444"
        )
        self.rom_status.pack(fill="x", padx=20, pady=(0, 10))

        # Botão selecionar
        btn_sel_rom = ctk.CTkButton(
            rom_frame,
            text="📁 Selecionar ROM",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.selecionar_rom
        )
        btn_sel_rom.pack(fill="x", padx=20, pady=(0, 15))

        # ══════════════════════════════════════════════════════════
        # INFORMAÇÕES
        # ══════════════════════════════════════════════════════════

        info_frame = ctk.CTkFrame(main_frame, fg_color="#1e293b")
        info_frame.pack(fill="x", pady=(0, 20))

        info_title = ctk.CTkLabel(
            info_frame,
            text="💡 EMULADORES COMPATÍVEIS",
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="w"
        )
        info_title.pack(fill="x", padx=15, pady=(10, 5))

        info_text = ctk.CTkLabel(
            info_frame,
            text="• Kega Fusion (Recomendado)\n"
                 "• RetroArch\n"
                 "• Gens\n"
                 "• Genesis Plus GX",
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="#94a3b8",
            justify="left"
        )
        info_text.pack(fill="x", padx=15, pady=(0, 10))

        # ══════════════════════════════════════════════════════════
        # BOTÃO FECHAR
        # ══════════════════════════════════════════════════════════

        btn_fechar = ctk.CTkButton(
            main_frame,
            text="✓ Fechar",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            fg_color="#10b981",
            hover_color="#059669",
            command=self.fechar
        )
        btn_fechar.pack(fill="x")

    def selecionar_emulador(self):
        """Seleciona emulador"""
        arquivo = filedialog.askopenfilename(
            title="Selecione o executável do Emulador",
            filetypes=[("Executáveis", "*.exe"), ("Todos", "*.*")],
            initialdir=r"C:\Program Files"
        )

        if arquivo:
            self.config.set('emulador_path', arquivo)
            self.emu_path_label.configure(text=arquivo)
            self.emu_status.configure(text="✓ Encontrado", text_color="#10b981")
            messagebox.showinfo("✓ Configurado", f"Emulador configurado:\n{os.path.basename(arquivo)}")
            self.parent.atualizar_status()

    def selecionar_rom(self):
        """Seleciona ROM"""
        arquivo = filedialog.askopenfilename(
            title="Selecione a ROM do jogo",
            filetypes=[
                ("ROMs Genesis/Mega Drive", "*.bin *.gen *.md *.smd"),
                ("Todos", "*.*")
            ],
            initialdir=os.path.expanduser("~")
        )

        if arquivo:
            self.config.set('rom_path', arquivo)
            self.rom_path_label.configure(text=arquivo)
            self.rom_status.configure(text="✓ Encontrada", text_color="#10b981")
            messagebox.showinfo("✓ Configurada", f"ROM configurada:\n{os.path.basename(arquivo)}")
            self.parent.atualizar_status()

    def fechar(self):
        """Fecha a janela"""
        self.destroy()


if __name__ == "__main__":
    app = STZLauncherModerno()
    app.mainloop()
