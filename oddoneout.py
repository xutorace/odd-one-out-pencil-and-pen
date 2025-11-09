import random
import pgzrun

WIDTH = 632
HEIGHT = 478
centerx = WIDTH / 2
centery = HEIGHT / 2

items = ["pen"]
game_over = False
currentlevel = 1
startspeed = 10
animations = []
final_level = 10
game_complete = False
items1 = []

def draw():
    global items1
    screen.blit("city", (0, 0))
    if game_over:
        display_message("GAME OVER!", "Try again")
    elif game_complete:
        display_message("GAME COMPLETED!", "Good job!")
    else:
        for i in items1:
            i.draw()

def handlegamecomplete():
    global currentlevel, items1, animations, game_complete
    stopanimations(animations)
    game_over = False
    if currentlevel == final_level:
        game_complete = True
    else:
        currentlevel += 1
        items1 = []
        animations = []

def stopanimations(animationstostop):
    for i in animationstostop:
        if i.running:
            i.stop()

def display_message(ht, st):
    screen.draw.text(ht, fontsize=60, center=(centerx, centery), color="red")
    screen.draw.text(st, fontsize=30, center=(centerx, centery + 30), color="red")

def on_mouse_down(pos):
    global items1, currentlevel
    for i in items1:
        if i.collidepoint(pos):
            if "pencil" in i.image:
                handlegamecomplete()
            else:
                handlegameover()

def update():
    global items1
    if len(items1) == 0:
        items1 = makeitems(currentlevel)

def makeitems(numofextraitems):
    itemstocreate = getoptiontocreate(numofextraitems)
    new_items = create_items(itemstocreate)
    layout_items(new_items)
    animateitems(new_items)
    return new_items

def create_items(itemstocreate):
    new_items = []
    for i in itemstocreate:
        item = Actor(i)
        new_items.append(item)
    return new_items

def getoptiontocreate(numofextraitems):
    # only one correct pencil, rest are pens
    itemstocreate = ["pencil"]
    for i in range(numofextraitems):
        itemstocreate.append(random.choice(items))
    return itemstocreate

def layout_items(itemstolayout):
    gaps = len(itemstolayout) + 1
    gapssize = WIDTH / gaps
    random.shuffle(itemstolayout)
    for i, j in enumerate(itemstolayout):
        newx = (i + 1) * gapssize
        j.x = newx

def animateitems(itemtoanimate):
    global animations
    for i in itemtoanimate:
        duration = max(2, startspeed - currentlevel)
        i.anchor = ("center", "bottom")
        animation = animate(i, duration=duration, on_finished=handlegameover, y=HEIGHT)
        animations.append(animation)

def handlegameover():
    global game_over
    game_over = True

pgzrun.go()
