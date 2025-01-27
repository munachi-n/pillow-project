"""
Image Cropper
"""
from PIL import Image

class ImageCropper:
    @staticmethod
    def crop(img: Image.Image, box: tuple) -> Image.Image:
        return img.crop(box)
    
    @staticmethod
    def center_crop(img: Image.Image, width: int, height: int) -> Image.Image:
        w, h = img.size
        left = (w - width) // 2
        top = (h - height) // 2
        right = left + width
        bottom = top + height
        return img.crop((left, top, right, bottom))
    
    @staticmethod
    def crop_square(img: Image.Image) -> Image.Image:
        w, h = img.size
        size = min(w, h)
        left = (w - size) // 2
        top = (h - size) // 2
        return img.crop((left, top, left + size, top + size))
