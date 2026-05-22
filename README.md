# 🖥️ Gerador de Wallpaper - Laboratório Digiboard

Este é um projeto desenvolvido em Python para automatizar e padronizar a criação de papéis de parede para os computadores de laboratório. O aplicativo possui uma interface gráfica (GUI) simples que permite escrever o nome do modelo de máquina sobre uma imagem de fundo padrão e salvar o arquivo final de forma rápida e prática.

---

## 🚀 Funcionalidades

- **Interface Gráfica Simples**: Caixa de entrada centralizada e botões de fácil acesso feitos em Tkinter.
- **Inserção Facilitada**: Digite o nome do modelo e simplesmente aperte a tecla **Enter** ou clique em **Gerar Wallpaper**.
- **Padronização Automática**: Converte o texto digitado automaticamente para letras maiúsculas e remove espaços desnecessários.
- **Personalização de Fundo**: Permite utilizar a imagem de fundo padrão `fundo_lab.png` localizada na mesma pasta ou selecionar um arquivo PNG personalizado direto do seu computador.
- **Visualização Consistente**: Centralização automática horizontal do texto na tela.
- **Tratamento de Erros**: O programa lida com ausência de arquivos de imagem ou fontes sem fechar ou quebrar, avisando o usuário o que houve de errado.

---

## 📦 Como Usar

### Pré-requisitos

Para rodar o script Python diretamente, você precisará do Python 3 instalado e da biblioteca de processamento de imagem **Pillow**:

```bash
pip install pillow
```

### Rodando o Script

Execute o script principal com o comando:

```bash
python gerador_wallpaper.py
```

1. Digite o nome do modelo no campo (ex: `Lab 01`).
2. Pressione **Enter** ou clique no botão **Gerar Wallpaper**.
3. Uma janela se abrirá para que você escolha onde deseja salvar a imagem final gerada.
4. *(Opcional)* Se você deseja mudar a imagem de fundo antes de gerar, clique em **Selecionar imagem base** e escolha um novo arquivo PNG.

---

## 🛠️ Como Gerar o Arquivo Executável (`.exe`)

Se você deseja distribuir o programa para outros computadores sem a necessidade de instalar o Python neles, você pode compilar o script em um executável standalone (`.exe`).

1. Instale o PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Gere o executável com a janela preta de comando oculta (usando `--noconsole`):
   ```bash
   pyinstaller --onefile --noconsole gerador_wallpaper.py
   ```

3. O arquivo gerado estará disponível na pasta `./dist/gerador_wallpaper.exe`.

> [!IMPORTANT]
> Lembre-se de colocar a imagem `fundo_lab.png` na mesma pasta do arquivo `.exe` recém-gerado para que ele a utilize como fundo padrão ao abrir de forma transparente.

---

## 📁 Estrutura do Projeto

* `gerador_wallpaper.py`: O código fonte principal em Python usando Tkinter e Pillow.
* `fundo_lab.png`: Imagem padrão utilizada como plano de fundo.
* `dist/`: Pasta contendo o executável final `.exe` gerado pelo PyInstaller.
* `build/`: Pasta de arquivos temporários usada no processo de compilação.
* `gerador_wallpaper.spec`: Arquivo de configurações de compilação criado pelo PyInstaller.

---

## 🎨 Customização (Para Desenvolvedores)

No código fonte do script `gerador_wallpaper.py`, você pode personalizar livremente a aparência do texto gerado:

- **Cor do texto**: Modifique a tupla RGBA na variável `cor_texto = (0, 166, 232, 255)` (o padrão é o azul corporativo da Digiboard).
- **Tamanho da fonte**: Modifique o valor `52` em `ImageFont.truetype("arialbd.ttf", 52)`.
- **Posição Vertical**: Se a sua imagem de fundo tiver um local específico (como uma faixa), ajuste o valor da variável `y = 385` para a altura exata em pixels desejada.

---
Desenvolvido com 💙 para a **Digiboard**.
