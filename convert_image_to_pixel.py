from PIL import Image
from math import sqrt
import pandas as pd

# Convert RGB code to color name
def rgb_to_color_name(rgb):
    default_colors = {
        "preto": (0, 0, 0),
        "branco": (255, 255, 255),
        "vermelho": (255, 0, 0),
        "verde": (0, 255, 0),
        "azul": (0, 0, 255),
        "amarelo": (255, 255, 0),
        "ciano": (0, 255, 255),
        "magenta": (255, 0, 255),
        "cinza": (128, 128, 128),
        "laranja": (255, 165, 0),
        "rosa": (255, 192, 203),
        "marrom": (139, 69, 19),
    }

    def distance(c1, c2):
        return sqrt(sum((a - b) ** 2 for a, b in zip(c1, c2)))

    color = min(default_colors.items(), key=lambda item: distance(rgb, item[1]))
    return color[0]

def pixel_mash_with_data(image_path, scale_factor):
    try:
        img = Image.open(image_path).convert("RGB")
    except FileNotFoundError:
        return None, "Erro: Arquivo da imagem não encontrado."
    except Exception as e:
        return None, f"Erro ao abrir imagem: {e}"

    # Get image size and divide by scale
    width, height = img.size
    new_width = width // scale_factor
    new_height = height // scale_factor
    img_small = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Get the pixels map
    pixels_data = []
    pixel_access = img_small.load()
    for y in range(new_height):
        for x in range(new_width):
            color = pixel_access[x, y]
            friendly_color = rgb_to_color_name(color)
            pixels_data.append({
                "x": x,
                "y": y,
                "R": color[0],
                "G": color[1],
                "B": color[2],
                "color": friendly_color
            })

    return img_small, pixels_data

if __name__ == "__main__":
    image_path = r"{image_path}"
    scale_factor = 20

    img, pixels = pixel_mash_with_data(image_path, scale_factor)

    if isinstance(img, Image.Image):
        img.show()
        img.save("pixelated_image.png")

        try:
            filename = "pixels_map.xlsx"
            df = pd.DataFrame(pixels)
            df.to_excel(filename, index=False)
            print(f"Arquivo {filename} salvo com sucesso!")
        except Exception as e:
            print(f"Erro ao salvar o Excel: {e}")

    else:
        print(pixels)
