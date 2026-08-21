# Especificações Técnicas - STZ Launcher

## 📊 Informações Gerais

**Versão:** 1.0  
**Linguagem:** Python 3.7+  
**Framework GUI:** Tkinter (nativo do Python)  
**Biblioteca de Imagens:** Pillow (PIL Fork)  
**Plataforma:** Windows (compatível com Linux/Mac com ajustes)

---

## 🎨 Interface Gráfica

### Dimensões da Janela

- **Tamanho Inicial:** 1024x430 pixels
- **Tamanho Mínimo:** 800x400 pixels
- **Redimensionável:** Sim
- **Tela Cheia:** Sim (F11)

### Paleta de Cores

```python
Background Principal: #1a1a2e (Azul escuro)
Background Secundário: #16213e (Azul navy)
Cor de Destaque: #00d4ff (Ciano)
Cor Secundária: #533483 (Roxo)
Cor de Sucesso: #00ff88 (Verde neon)
Cor de Erro: #e94560 (Vermelho coral)
Texto Principal: #ffffff (Branco)
Texto Secundário: #8892b0 (Cinza azulado)
```

### Recursos Visuais

- ✅ Background com imagem do Figma (redimensionável)
- ✅ Logo personalizado
- ✅ Botões com estilo flat design
- ✅ Status indicators em tempo real
- ✅ Animações de hover nos botões
- ✅ Interface responsiva

---

## 🔧 Funcionalidades

### Sistema de Configuração

**Arquivo:** `launcher_config.json`  
**Formato:** JSON  
**Localização:** Mesma pasta do executável

**Estrutura:**
```json
{
    "emulador_path": "C:\\caminho\\para\\emulador.exe",
    "rom_path": "C:\\caminho\\para\\jogo.bin"
}
```

### Gerenciamento de Arquivos

- **ConfigManager:** Classe para salvar/carregar configurações
- **Persistência:** Automática ao alterar configurações
- **Validação:** Verifica existência de arquivos antes de executar

### Sistema de Imagens

**Imagens Suportadas:**
- `Sonic the Hedgehog 2 - Launcher Editável.png` (Background)
- `STZ LAUNCHER.png` (Logo)

**Processamento:**
- Redimensionamento dinâmico com Pillow
- Manutenção de proporção (opcional)
- Filtro LANCZOS para alta qualidade
- Cache de imagens para performance

---

## ⚙️ Componentes Principais

### Classe: `ConfigManager`

**Responsabilidades:**
- Carregar configurações do JSON
- Salvar configurações no JSON
- Fornecer interface get/set

**Métodos:**
```python
carregar_config()      # Carrega do arquivo
salvar_config()        # Salva no arquivo
get(key, default)      # Obtém valor
set(key, value)        # Define valor
```

### Classe: `STZLauncher`

**Responsabilidades:**
- Gerenciar interface gráfica
- Controlar fluxo de execução
- Integrar emulador e ROM

**Métodos Principais:**
```python
__init__(root)                    # Inicialização
criar_interface()                 # Constrói a UI
carregar_imagens()                # Carrega PNGs
redimensionar_imagem()            # Redimensiona imagens
toggle_fullscreen()               # Alterna tela cheia
selecionar_emulador()             # Diálogo de seleção
selecionar_rom()                  # Diálogo de seleção
verificar_configuracao()          # Valida config
iniciar_jogo()                    # Executa emulador
abrir_configuracoes()             # Janela de config
```

---

## 🎮 Integração com Emuladores

### Emuladores Testados/Compatíveis

| Emulador | Compatibilidade | Linha de Comando |
|----------|----------------|------------------|
| Kega Fusion | ✅ Completa | `Fusion.exe ROM.bin` |
| RetroArch | ✅ Completa | `retroarch.exe ROM.bin` |
| Gens | ✅ Completa | `gens.exe ROM.bin` |
| Genesis Plus GX | ✅ Completa | `genplusgx.exe ROM.bin` |

### Formatos de ROM Suportados

- `.bin` - Genesis Binary
- `.gen` - Genesis ROM
- `.md` - Mega Drive ROM
- `.smd` - Super Magic Drive

---

## 🖱️ Eventos e Atalhos

### Eventos de Teclado

| Tecla | Função |
|-------|--------|
| F11 | Alternar tela cheia |
| ESC | Sair da tela cheia |

### Eventos de Mouse

| Ação | Função |
|------|--------|
| Clique em "JOGAR" | Inicia o jogo |
| Clique em "CONFIGURAÇÕES" | Abre janela de config |
| Clique em "SAIR" | Fecha o launcher |
| Arraste bordas | Redimensiona janela |

### Eventos de Janela

| Evento | Handler |
|--------|---------|
| Configure | `on_window_configure()` |
| Resize | `on_resize()` |

---

## 🔒 Validações de Segurança

### Verificações Implementadas

1. **Emulador:**
   - ✅ Caminho existe
   - ✅ Arquivo é executável (.exe)
   - ✅ Permissões de leitura

2. **ROM:**
   - ✅ Caminho existe
   - ✅ Formato válido
   - ✅ Permissões de leitura

3. **Execução:**
   - ✅ Subprocess isolado
   - ✅ STDOUT/STDERR redirecionados
   - ✅ Tratamento de exceções

---

## 📦 Dependências

### Bibliotecas Python

```python
tkinter          # GUI (nativo)
Pillow >= 10.0.0 # Manipulação de imagens
subprocess       # Execução de processos
json             # Configurações
os               # Sistema de arquivos
```

### Instalação de Dependências

```bash
pip install -r requirements.txt
```

Ou individual:
```bash
pip install Pillow
```

---

## 🚀 Processo de Execução

### Fluxo Principal

```
1. Iniciar aplicação
   └─> Criar janela principal (Tkinter)
   └─> Carregar ConfigManager
   └─> Carregar imagens do Figma
   └─> Construir interface
   └─> Verificar primeira execução
       └─> Se primeira vez:
           └─> Mostrar assistente
           └─> Selecionar emulador
           └─> Selecionar ROM

2. Aguardar ação do usuário
   └─> Botão "JOGAR":
       └─> Verificar configurações
       └─> Validar arquivos
       └─> Executar emulador com ROM
   └─> Botão "CONFIGURAÇÕES":
       └─> Abrir janela de configuração
       └─> Permitir alterações
   └─> Botão "SAIR":
       └─> Fechar aplicação
```

---

## 🐛 Tratamento de Erros

### Erros Capturados

1. **Configuração:**
   - Emulador não configurado
   - ROM não configurada
   - Arquivos não encontrados

2. **Execução:**
   - Falha ao iniciar emulador
   - Permissões insuficientes
   - Processo crashou

3. **Interface:**
   - Imagens não encontradas (fallback para texto)
   - Falha ao redimensionar
   - Erro ao criar janela

### Mensagens ao Usuário

- ✅ Mensagens claras e informativas
- ✅ Sugestões de solução
- ✅ Avisos antes de ações importantes

---

## 🔄 Atualizações Futuras (Sugestões)

### Recursos Planejados

- [ ] Suporte a múltiplas ROMs (lista)
- [ ] Screenshots integrados
- [ ] Save states
- [ ] Seleção de temas
- [ ] Histórico de jogos recentes
- [ ] Filtros de imagem customizáveis
- [ ] Suporte a controles/joysticks
- [ ] Multi-idioma

---

## 📄 Licença

**Software Livre** - Pode ser modificado e redistribuído.

**Nota:** Sonic the Hedgehog 2 © SEGA 1992. Este launcher não inclui o jogo ou emulador.

---

## 👨‍💻 Informações de Desenvolvimento

**Desenvolvido com:**
- Python 3.14.2
- Tkinter (built-in)
- Pillow 10.x
- Visual Studio Code

**Testado em:**
- Windows 11
- Python 3.7+

**Estrutura do Código:**
- Programação Orientada a Objetos
- Separação de responsabilidades
- Código documentado
- Tratamento robusto de erros

---

**Última atualização:** 2026  
**Status:** Estável ✅
