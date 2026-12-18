# Panels are read directly from the original contact sheets.
define cut = Dissolve(.16)
define flash = Fade(.04, .02, .19, color="#fae9da")
define beat = Character(None, what_color="#b5c8db", what_italic=True)
init python:
    # Each key points to a sheet and a one-based cell in reading order.
    panel_index = {
        1:11, 2:12, 3:13, 4:14, 5:51, 6:52, 7:61, 8:62, 9:21,
        10:75, 11:25, 12:64, 13:15, 14:31, 15:32, 16:36, 17:41,
        18:43, 19:101, 20:103, 21:45, 22:46, 23:16, 24:26, 25:13,
        26:81, 27:82, 28:83, 29:84, 30:53, 31:54, 32:55, 33:56,
        34:63, 35:23, 36:22, 37:65, 38:66, 39:76, 40:103, 41:91,
        42:92, 43:93, 44:94, 45:22, 46:24, 47:42, 48:33, 49:32,
        50:14, 51:34, 52:35, 53:44, 54:102, 55:104, 56:95, 57:96, 58:105, 59:106
    }
    row_edges = {5:(0,367,731,1145)}
    def still(number, width):
        sheet, tile = divmod(panel_index[number], 10)
        path = 'panels/r%d.png' % sheet
        w,h = renpy.image_size(path)
        col,row = (tile-1)%2, (tile-1)//2
        edges = row_edges.get(sheet, (0,h//3,2*h//3,h))
        x,y = w*col//2,edges[row]
        rect = (x+4,y+4,w//2-8,edges[row+1]-y-8)
        return Transform(im.Crop(path, rect), xysize=(width,width*9//16))

    def frame_art(number, width=None):
        if width:
            return still(number, width)
        return Composite((1280,720), (0,0), Solid("#070f19",xysize=(1280,720)),
                         (160,0),still(number,960))

screen full_frame():
    modal True
    add Transform(renpy.game.context().scene_lists.get_displayable_by_tag("master","illustration") or Solid("#08131e"), crop=(160,0,960,540),xysize=(1280,720))
    button:
        xfill True
        yfill True
        action Hide("full_frame")
    key "game_menu" action Hide("full_frame")
    key "K_SPACE" action Hide("full_frame")
    key "K_RETURN" action Hide("full_frame")
    key "K_v" action Hide("full_frame")

screen chapter_card(n, title):
    add Solid("#0c1621")
    add still([1,7,14,17,22][n-1],1280) at drift
    add Solid("#07121cd0")
    vbox:
        align (.5,.5)
        at rise_in()
        spacing 13
        text "THE LAST SUMMER    /    0[n]" size 18 color "#79e1cb" xalign .5
        text title.upper() font headline size 84 color "#fff0db" xalign .5
        add Solid("#ff643d") xysize (108,5) xalign .5 at accent
        text "CLICK TO CONTINUE" size 15 font heavy color "#bfcedb" xalign .5 at hint_pulse
    button:
        xfill True
        yfill True
        action Return()
    key "K_RETURN" action Return()
    key "K_SPACE" action Return()

screen advance_insert():
    button:
        xfill True
        yfill True
        action Return()
    key "K_RETURN" action Return()
    key "K_SPACE" action Return()
    text "CONTINUE   ›" size 16 color "#ffda99" align (.93,.93)

screen poll():
    add Solid("#0b1421")
    vbox:
        align (.5,.47)
        spacing 25
        text "COMMON ROOM    /    JAKE" color "#77ddc8" size 18
        text "Interview on Wednesday. Which shirt?" size 36
        hbox:
            spacing 16
            for i in (17,47):
                vbox:
                    spacing 10
                    add frame_art(i,560)
                    text ("01   /   Oxford" if i==17 else "02   /   Button-down") size 20
        text "9 replies" color "#ffda99" size 18
    use advance_insert()

screen diagram(solution):
    add Solid("#0b1421")
    grid 8 8:
        pos (100,88)
        for i in range(64):
            fixed:
                xysize (66,66)
                add Solid("#b4ded0" if (i//8+i%8)%2==0 else "#487080")
                if i in (7,13,14 if solution else 22):
                    text ("K" if i in (7,13) else "Q") color ("#122032" if i==7 else "#fff6d7") size 45 bold True outlines [(2,"#152739")] align (.5,.5)
    vbox:
        pos (716,255)
        spacing 18
        text "JAKE’S GAME   /   BLACK TO MOVE" color "#77ddc8" size 18
        text ("Queen to g7." if solution else "A draw?") size 49 bold True
        text ("Checkmate." if solution else "White has a king and queen.") size 24
    use advance_insert()

transform drive(x1,x2,t):
    xpos x1
    linear t xpos x2
screen replay_goal():
    add Solid("#091725")
    text "MATCH REPLAY   /   OWN GOAL" pos (80,65) size 22 color "#77ddc8"
    add Solid("#1c6158") pos (80,155) xysize (1120,400)
    add Solid("#dbf2e8") pos (1100,265) xysize (5,180)
    add Solid("#e67440") ypos 330 xysize (85,50) at drive(110,430,1.0)
    add Solid("#78baff") ypos 330 xysize (85,50) at push_car
    text "O" size 47 ypos 325 at roll_ball
    timer 3.2 action Return()
    use advance_insert()
transform push_car:
    xpos 515
    pause 1.0
    linear .55 xpos 720
transform roll_ball:
    xpos 805
    pause 1.55
    linear .85 xpos 1130

screen profile_view():
    add Solid("#0b1421")
    vbox:
        align (.5,.46)
        spacing 16
        text "COMMON ROOM   /   PUBLIC PROFILE" color "#77ddc8" size 16
        add frame_art(20,600)
        text "[player_name] · 18" size 34 bold True
        if coffee:
            text "Teach me your favorite game. Loser buys coffee. Fair warning, if you pick chess I'm getting the expensive one." xmaximum 720 size 22
        else:
            text "I play tournament chess and spend way too much money on records. Anyone know a good place to buy used vinyl near campus?" xmaximum 720 size 22
        text "INBOX   /   0 messages" color "#ffda99" size 18
    use advance_insert()
