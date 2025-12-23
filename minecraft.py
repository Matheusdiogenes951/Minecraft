from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
app = Ursina()
player = FirstPersonController()
Sky()

boxes = []
for z in range(20):
    for x in range(20):
        box = Button(color=color.white, model='cube', position=(x,0,z), texture='grass.png', parent=scene, orign_y=0.5)
        boxes.append(box)   

def input(key):
    for box in boxes:
        if box.hovered:
            if key == 'left mouse down':
                new = Button(color=color.white, model='cube', position=box.position + mouse.normal, texture='grass.png', parent=scene, orign_y=0.5)
                boxes.append(new)
            if key == 'right mouse down':
                boxes.remove(box)
                destroy(box)    

app.run()