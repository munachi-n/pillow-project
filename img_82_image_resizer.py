"""
Image Resizer
"""
from PIL import Image

class ImageResizer:
    @staticmethod
    def resize(img: Image.Image, width: int, height: int) -> Image.Image:
        return img.resize((width, height))
    
    @staticmethod
    def resize_ratio(img: Image.Image, scale: float) -> Image.Image:
        w, h = img.size
        return img.resize((int(w * scale), int(h * scale)))
    
    @staticmethod
    def thumbnail(img: Image.Image, max_size: tuple) -> Image.Image:
        img_copy = img.copy()
        img_copy.thumbnail(max_size)
        return img_copy
    
    @staticmethod
    def fit(img: Image.Image, size: tuple) -> Image.Image:
        img_copy = img.copy()
        img_copy.thumbnail(size, Image.Resampling.LANCZOS)
        return img_copy
