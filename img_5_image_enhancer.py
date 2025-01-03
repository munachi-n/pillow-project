"""
Image Enhancer
"""
from PIL import Image, ImageEnhance

class ImageEnhancer:
    @staticmethod
    def brightness(img: Image.Image, factor: float) -> Image.Image:
        return ImageEnhance.Brightness(img).enhance(factor)
    
    @staticmethod
    def contrast(img: Image.Image, factor: float) -> Image.Image:
        return ImageEnhance.Contrast(img).enhance(factor)
    
    @staticmethod
    def color(img: Image.Image, factor: float) -> Image.Image:
        return ImageEnhance.Color(img).enhance(factor)
    
    @staticmethod
    def sharpness(img: Image.Image, factor: float) -> Image.Image:
        return ImageEnhance.Sharpness(img).enhance(factor)
