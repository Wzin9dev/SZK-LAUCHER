# 🎮 STZ LAUNCHER - Interface Moderna

Launcher com interface **moderna e bonita** usando CustomTkinter!

## ✨ Características

- ✅ **Interface moderna** estilo dark theme
- ✅ **Animações suaves** e transições
- ✅ **Design responsivo** - redimensiona perfeitamente
- ✅ **Modo tela cheia** (F11)
- ✅ **Cores vibrantes** e ícones
- ✅ **Fácil de usar** - interface intuitiva
- ✅ **Status em tempo real** do emulador e ROM

## 📸 Visual

A interface possui:
- 🎨 **Dark Theme** elegante
- 🔵 **Cores modernas** (azul, roxo, verde)
- 🎯 **Botões grandes** e clicáveis
- 📊 **Status visual** com ícones
- ⚡ **Efeitos hover** nos botões

## 🚀 Como Usar

### Instalação Rápida (Recomendado)

1. **Duplo clique em:**
   ```
   INICIAR_LAUNCHER.bat
   ```
   
2. O script instala tudo automaticamente!

### Instalação Manual

1. **Instalar CustomTkinter:**
   ```bash
   pip install customtkinter
   ```

2. **Executar:**
   ```bash
   python launcher_moderno.py
   ```

## 🎯 Funcionalidades

### Tela Principal

- **Botão JOGAR** 🎮
  - Grande, verde e destacado
  - Inicia o jogo instantaneamente
  
- **Status em Tempo Real** 📊
  - Emulador: mostra se está configurado
  - ROM: mostra se está configurada
  - Cores indicam o status (verde=ok, amarelo=aviso, vermelho=erro)

- **Configurações** ⚙
  - Abre janela moderna de configuração
  - Interface limpa e organizada

- **Sobre** ℹ
  - Informações do launcher

- **Sair** ✕
  - Fecha o launcher

### Janela de Configurações

**Selecionar Emulador:**
- Clique em "📁 Selecionar Emulador"
- Escolha o .exe do seu emulador
- Status atualiza automaticamente

**Selecionar ROM:**
- Clique em "📁 Selecionar ROM"
- Escolha o arquivo do jogo
- Status atualiza automaticamente

**Lista de Emuladores Compatíveis:**
- Kega Fusion (Recomendado)
- RetroArch
- Gens
- Genesis Plus GX

## ⌨️ Atalhos

| Tecla | Função |
|-------|--------|
| **F11** | Ativar/Desativar Tela Cheia |
| **ESC** | Sair da Tela Cheia |

## 🎨 Paleta de Cores

```
Azul Primário:   #1e40af (Botões principais)
Roxo Secundário: #7c3aed (Botão Sobre)
Verde Sucesso:   #10b981 (Botão Jogar + Status OK)
Vermelho Erro:   #ef4444 (Botão Sair + Erros)
Amarelo Aviso:   #f59e0b (Avisos)
Ciano Destaque:  #60a5fa (Títulos)
```

## 📁 Estrutura de Arquivos

```
SZK LAUCHER/
├── launcher_moderno.py          ⭐ Launcher principal
├── INICIAR_LAUNCHER.bat         🚀 Executável rápido
├── requirements.txt             📦 Dependências
├── launcher_config.json         ⚙️ Configurações (auto-criado)
└── README_MODERNO.md            📖 Este arquivo
```

## 🔧 Requisitos

- **Python 3.7+**
- **CustomTkinter 5.0+**
- **Windows** (testado no Windows 10/11)

## 💡 Vantagens do CustomTkinter

✅ Muito mais bonito que Tkinter padrão  
✅ Cores modernas e gradientes  
✅ Animações suaves  
✅ Widgets modernos (botões arredondados, switches, etc)  
✅ Dark theme nativo  
✅ Fácil de personalizar  

## 🐛 Solução de Problemas

### "ModuleNotFoundError: No module named 'customtkinter'"

```bash
pip install customtkinter
```

### "Python não encontrado"

Instale Python em: https://www.python.org/downloads/  
⚠️ Marque "Add Python to PATH" durante instalação

### Janela não abre

```bash
# Teste se está instalado
python -c "import customtkinter; print('OK')"

# Se der erro, reinstale
pip uninstall customtkinter
pip install customtkinter
```

### Botões não funcionam

- Verifique se o emulador está configurado
- Verifique se a ROM está configurada
- Os caminhos devem existir no sistema

## 🎉 Recursos Futuros

Ideias para próximas versões:

- [ ] Tema claro/escuro alternável
- [ ] Lista de ROMs recentes
- [ ] Screenshots dos jogos
- [ ] Controles/joystick configuráveis
- [ ] Multi-idioma
- [ ] Biblioteca de jogos
- [ ] Save states integrados

## 📝 Changelog

**v1.0 - Versão Inicial**
- ✅ Interface moderna com CustomTkinter
- ✅ Configuração de emulador e ROM
- ✅ Status visual em tempo real
- ✅ Modo tela cheia
- ✅ Design responsivo

---

## 👨‍💻 Tecnologias

- **Python 3.14.2**
- **CustomTkinter 5.x**
- **JSON** (configurações)

---

**Desenvolvido com ❤️ | © 2024**

**Divirta-se jogando! 🎮🚀**
