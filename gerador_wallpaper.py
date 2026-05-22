import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont


class WallpaperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Wallpaper - Laboratório")
        self.root.geometry("420x260")
        self.root.resizable(False, False)

        self.base_image_path = "fundo_lab.png"

        tk.Label(root, text="Nome do modelo:", font=("Arial", 11)).pack(pady=(20, 5))

        self.entry_modelo = tk.Entry(root, font=("Arial", 16), justify="center")
        self.entry_modelo.pack(padx=30, fill="x")
        self.entry_modelo.insert(0, "")

        tk.Button(
            root,
            text="Selecionar imagem base",
            command=self.selecionar_base,
            height=2
        ).pack(pady=10, fill="x", padx=30)

        tk.Button(
            root,
            text="Gerar Wallpaper",
            command=self.gerar_wallpaper,
            height=2,
            bg="#00AEEF",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(pady=10, fill="x", padx=30)

        # Associa a tecla Enter à função de gerar wallpaper
        self.root.bind('<Return>', self.gerar_wallpaper)

    def selecionar_base(self):
        path = filedialog.askopenfilename(
            title="Selecione o fundo_lab.png",
            filetypes=[("Imagens PNG", "*.png"), ("Todos os arquivos", "*.*")]
        )

        if path:
            self.base_image_path = path
            messagebox.showinfo("OK", "Imagem base selecionada com sucesso!")

    def gerar_wallpaper(self, event=None):
        modelo = self.entry_modelo.get().strip().upper()

        if not modelo:
            messagebox.showwarning("Atenção", "Digite o nome do modelo.")
            return

        try:
            img = Image.open(self.base_image_path).convert("RGBA")
            draw = ImageDraw.Draw(img)

            largura, altura = img.size

            try:
                fonte = ImageFont.truetype("arialbd.ttf", 52)
            except:
                fonte = ImageFont.load_default()

            cor_texto = (0, 166, 232, 255)

            bbox = draw.textbbox((0, 0), modelo, font=fonte)
            texto_largura = bbox[2] - bbox[0]
            texto_altura = bbox[3] - bbox[1]

            x = (largura - texto_largura) // 2
            y = 385

            draw.text((x, y), modelo, font=fonte, fill=cor_texto)

            saida = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png")],
                initialfile=f"{modelo.replace(' ', '')}_fundo_lab.png"
            )

            if saida:
                img.save(saida)
                messagebox.showinfo("Sucesso", "Wallpaper gerado com sucesso!")

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar imagem:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WallpaperApp(root)
    root.mainloop()