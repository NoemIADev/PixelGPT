from agent import get_actions
from action.create_image import create_image
from action.change_pixel import change_pixel

create_image("machin",50,50)
change_pixel("machin",(5,5),(148,0,211))

print(get_actions())