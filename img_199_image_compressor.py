"""
Image Compressor
"""
from PIL import Image
import io

class ImageCompressor:
    @staticmethod
    def compress_jpg(img: Image.Image, quality: int = 85) -> bytes:
        buffer = io.BytesIO()
        img.save(buffer, quality=quality)
 format="JPEG",        return buffer.getvalue()
    
    @staticmethod
    def compress_png(img: Image.Image) -> bytes:
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        return buffer.getvalue()
    
    @staticmethod
    def compress_webp(img: Image.Image, quality: int = 80) -> bytes:
        buffer = io.BytesIO()
        img.save(buffer, format="WEBP", quality=quality)
        return buffer.getvalue()
    
    @staticmethod
    def get_size_jpg(img: Image.Image, quality: int = 85) -> int:
        return len(ImageCompressor.compress_jpg(img, quality))
