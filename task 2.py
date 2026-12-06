import turtle
 
def perform_switch_case(state, t, turn, schetchik, tek_visota,
                        visota, dlina, rezhim):
    if state == "INIT":
        t.setheading(0)
        return "RIGHT", turn, schetchik, tek_visota, rezhim
 
    if state == "RIGHT":
        t.forward(30)
        schetchik += 1
        if schetchik >= dlina and rezhim == "zmeyka":
            schetchik = 0
            tek_visota += 1
            t.setheading(90)
            return "UP", turn, schetchik, tek_visota, rezhim
        if schetchik >= dlina and rezhim != "zmeyka":
            return "STOP", turn, schetchik, tek_visota, rezhim
 
    if state == "UP":
        t.forward(30)
        schetchik += 1
        if schetchik >= 1 and tek_visota < visota and tek_visota % 2 == 1:
            schetchik = 0
            t.setheading(180)
            return "LEFT", turn, schetchik, tek_visota, rezhim
        if schetchik >= 1 and tek_visota < visota and tek_visota % 2 == 0:
            schetchik = 0
            t.setheading(0)
            return "RIGHT", turn, schetchik, tek_visota, rezhim
        if schetchik >= 1 and tek_visota >= visota:
            schetchik = 0
            rezhim = "dop_right"
            t.setheading(0)
            return "RIGHT", turn, schetchik, tek_visota, rezhim
 
    if state == "LEFT":
        t.forward(30)
        schetchik += 1
        if schetchik >= dlina:
            schetchik = 0
            tek_visota += 1
            t.setheading(90)
            return "UP", turn, schetchik, tek_visota, rezhim
 
    return state, turn, schetchik, tek_visota, rezhim
 
 
def draw():
    start_state = "INIT"
    end_state = "STOP"
    visota = 4
    tek_visota = 0
    dlina = 5
    schetchik = 0
    rezhim = "zmeyka"
    turn = 1
 
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-dlina * 30, -visota * 30 - 60)
    t.pendown()
 
    curr_state = start_state
    while curr_state != end_state:
        curr_state, turn, schetchik, tek_visota, rezhim = (
            perform_switch_case(
                curr_state, t, turn, schetchik,
                tek_visota, visota, dlina, rezhim
            )
        )
    turtle.done()
 
 
if __name__ == "__main__":
    draw()
