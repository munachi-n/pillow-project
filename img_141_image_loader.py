"""
Image Loader
"""
from PIL import Image
import os

class ImageLoader:
    @staticmethod
    def load(path: str) -> Image.Image:
        return Image.open(path)
    
    @staticmethod
    def load_rgb(path: str) -> Image.Image:
        img = Image.open(path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        return img
    
    @staticmethod
    def load_grayscale(path: str) -> Image.Image:
        return Image.open(path).convert("L")
    
    @staticmethod
    def load_multiple(paths: list) -> list:
        return [Image.open(p) for p in paths]
