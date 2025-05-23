"""
Image Filters
"""
from PIL import Image, ImageFilter, ImageEnhance

class ImageFilter:
    @staticmethod
    def blur(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.BLUR)
    
    @staticmethod
    def contour(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.CONTOUR)
    
    @staticmethod
    def detail(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.DETAIL)
    
    @staticmethod
    def edge_enhance(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.EDGE_ENHANCE)
    
    @staticmethod
    def sharpen(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.SHARPEN)
    
    @staticmethod
    def smooth(img: Image.Image) -> Image.Image:
        return img.filter(ImageFilter.SMOOTH)
