"""
Image Rotator
"""
from PIL import Image

class ImageRotator:
    @staticmethod
    def rotate(img: Image.Image, angle: float) -> Image.Image:
        return img.rotate(angle, expand=True)
    
    @staticmethod
    def rotate_90_cw(img: Image.Image) -> Image.Image:
        return img.transpose(Image.ROTATE_270)
    
    @staticmethod
    def rotate_90_ccw(img: Image.Image) -> Image.Image:
        return img.transpose(Image.ROTATE_90)
    
    @staticmethod
    def flip_horizontal(img: Image.Image) -> Image.Image:
        return img.transpose(Image.FLIP_LEFT_RIGHT)
    
    @staticmethod
    def flip_vertical(img: Image.Image) -> Image.Image:
        return img.transpose(Image.FLIP_TOP_BOTTOM)
