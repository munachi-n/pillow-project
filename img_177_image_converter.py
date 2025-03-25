"""
Image Converter
"""
from PIL import Image

class ImageConverter:
    @staticmethod
    def to_rgb(img: Image.Image) -> Image.Image:
        return img.convert("RGB")
    
    @staticmethod
    def to_rgba(img: Image.Image) -> Image.Image:
        return img.convert("RGBA")
    
    @staticmethod
    def to_grayscale(img: Image.Image) -> Image.Image:
        return img.convert("L")
    
    @staticmethod
    def to_binary(img: Image.Image, threshold: int = 128) -> Image.Image:
        gray = img.convert("L")
        return gray.point(lambda x: 255 if x > threshold else 0)
    
    @staticmethod
    def to_p_mode(img: Image.Image) -> Image.Image:
        return img.convert("P")
