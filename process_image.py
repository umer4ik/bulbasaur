from PIL import Image, ImageOps

def extract_extension(filename=""):
    extension = filename.split('.')[-1]
    return extension

def remove_extension(filename=""):
    parts = filename.split('.')
    return ''.join(parts[:len(parts) - 1:])

def create_thumbnail(filepath="", filename=""):
    extension = extract_extension(filename)
    filepath_wo_ext = remove_extension(filepath)
    filename_wo_ext = remove_extension(filename)
    thumbnail_path = f"{filepath_wo_ext}-thumb.{extension}"
    thumbnail_name = f"{filename_wo_ext}-thumb.{extension}"
    with Image.open(filepath) as im:
        ImageOps.contain(im, (400, 400)).save(thumbnail_path)
    return thumbnail_name
