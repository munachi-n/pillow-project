"""
Image Draw
"""
from PIL import Image, ImageDraw, ImageFont

class ImageDraw:
    @staticmethod
    def draw_rectangle(img: Image.Image, box: tuple, fill=None, outline=None, width: int = 1):
        draw = ImageDraw.Draw(img)
        draw.rectangle(box, fill=fill, outline=outline, width=width)
        return img
    
    @staticmethod
    def draw_ellipse(img: Image.Image, box: tuple, fill=None, outline=None):
        draw = ImageDraw.Draw(img)
        draw.ellipse(box, fill=fill, outline=outline)
        return img
    
    @staticmethod
    def draw_line(img: Image.Image, coords: tuple, fill=None, width: int = 1):
        draw = ImageDraw.Draw(img)
        draw.line(coords, fill=fill, width=width)
        return img
    
    @staticmethod
    def draw_text(img: Image.Image, pos: tuple, text: str, fill=None, font_size: int = 20):
        draw = ImageDraw.Draw(img)
        draw.text(pos, text, fill=fill)
        return img
