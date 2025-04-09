"""
Image Saver
"""
from PIL import Image
import os

class ImageSaver:
    @staticmethod
    def save(img: Image.Image, path: str, quality: int = 95):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        img.save(path, quality=quality)
    
    @staticmethod
    def save_jpg(img: Image.Image, path: str, quality: int = 95):
        if img.mode == "RGBA":
            img = img.convert("RGB")
        img.save(path, "JPEG", quality=quality)
    
    @staticmethod
    def save_png(img: Image.Image, path: str, optimize: bool = True):
        img.save(path, "PNG", optimize=optimize)
    
    @staticmethod
    def save_webp(img: Image.Image, path: str, quality: int = 80):
        img.save(path, "WEBP", quality=quality)
