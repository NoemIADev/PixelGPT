from PIL import Image

def change_pixel(name:str,position:tuple[int,int],color:tuple[int,int,int]):
    '''change le pixel sur une image selon une position donnée
    param ---> position en pixel et color en RGB'''
    with Image.open(name) as im:
        im.putpixel(position,color)
        im.save(name,"PNG")


