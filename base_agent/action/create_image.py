from PIL import Image

def create_image(name,height,width):
    create = Image.new("RGBA",(width, height), (255,100,200))
    create.save(f"{name}","PNG")
