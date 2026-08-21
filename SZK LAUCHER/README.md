# STZ LAUNCHER - Mega Drive Launcher

Launcher gráfico para jogos de Mega Drive/Genesis com interface baseada em designs do Figma.

## 🎮 Características

- ✅ Interface gráfica moderna com suas imagens do Figma
- ✅ Suporte para **redimensionamento** de janela
- ✅ Modo **tela cheia** (F11)
- ✅ Configuração fácil de emulador e ROM
- ✅ Salva configurações automaticamente
- ✅ Compatível com qualquer emulador Genesis/Mega Drive

## 📋 Requisitos

- Python 3.7 ou superior
- Pillow (para manipulação de imagens)
- Um emulador de Mega Drive (Kega Fusion, RetroArch, etc.)
- ROM de jogo Genesis/Mega Drive

## 🚀 Instalação

### Método 1: Executável Batch (Mais Fácil)

1. Dê um duplo clique em `INICIAR_LAUNCHER.bat`
2. O script irá verificar e instalar as dependências automaticamente
3. O launcher será iniciado

### Método 2: Manual

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute o launcher:
```bash
python launcher.py
```

## 🎯 Como Usar

### Primeira Execução

1. O launcher detectará que é a primeira vez e abrirá um assistente
2. **Passo 1:** Selecione o executável do seu emulador (.exe)
3. **Passo 2:** Selecione a ROM do jogo (.bin, .gen, .md, .smd)
4. Pronto! Clique em **JOGAR** para iniciar

### Atalhos de Teclado

- **F11** - Ativar/desativar tela cheia
- **ESC** - Sair do modo tela cheia

### Configurações

- Clique em **CONFIGURAÇÕES** para alterar emulador ou ROM a qualquer momento
- As configurações são salvas automaticamente em `launcher_config.json`

## 🎨 Imagens Incluídas

O launcher usa as seguintes imagens do Figma:

- `Sonic the Hedgehog 2 - Launcher Editável.png` - Fundo principal
- `STZ LAUNCHER.png` - Logo

## 🖥️ Emuladores Recomendados

- **Kega Fusion** (Recomendado) - [Download](https://www.carpeludum.com/kega-fusion/)
- **RetroArch** - [Download](https://www.retroarch.com/)
- **Gens** - Emulador clássico
- **Genesis Plus GX** - Alta precisão

## 📁 Estrutura de Arquivos

```
SZK LAUCHER/
├── launcher.py                                    # Código principal
├── INICIAR_LAUNCHER.bat                           # Executável fácil
├── requirements.txt                               # Dependências
├── launcher_config.json                           # Configurações (criado automaticamente)
├── Sonic the Hedgehog 2 - Launcher Editável.png  # Imagem de fundo
├── STZ LAUNCHER.png                               # Logo
└── README.md                                       # Este arquivo
```

## 🔧 Solução de Problemas

### "Python não encontrado"
- Instale o Python em: https://www.python.org/downloads/
- Durante a instalação, marque "Add Python to PATH"

### "Imagens não carregam"
- Verifique se as imagens PNG estão na mesma pasta do `launcher.py`
- Os nomes devem ser exatamente:
  - `Sonic the Hedgehog 2 - Launcher Editável.png`
  - `STZ LAUNCHER.png`

### "Erro ao instalar Pillow"
```bash
python -m pip install --upgrade pip
pip install Pillow
```

### Janela não redimensiona corretamente
- Clique e arraste as bordas da janela
- Use F11 para tela cheia
- Tamanho mínimo: 800x400 pixels

## 📝 Notas

- O launcher **não modifica** seus arquivos de emulador ou ROM
- Todas as configurações são armazenadas em `launcher_config.json`
- O launcher pode ser usado com **qualquer jogo** Genesis/Mega Drive
- Compatível com Windows (testado no Windows 10/11)

## 🎉 Créditos

- Interface: Design do Figma
- Desenvolvido com Python + Tkinter + Pillow
- © SEGA 1992 (Sonic the Hedgehog 2)

---

**Divirta-se jogando! 🦔💨**
