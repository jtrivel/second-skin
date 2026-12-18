define config.check_conflicting_properties = True
define config.name = "Second Skin"
define config.version = "0.7"
define config.save_directory = "SecondSkin-SixWeeks"
define config.screen_width = 1280
define config.screen_height = 720
define config.window = "auto"
image kitchen = Transform("stills/alex_08.png", zoom=1.022, yalign=0.0)
image desk = Transform("stills/alex_03.png", xysize=(1280, 720))
image midnight = Solid("#10212c")

screen main_menu():
    tag menu
    add "desk"
    add Solid("#07131fe6") xsize 416
    vbox:
        xpos 55
        ycenter 350
        spacing 17
        text "01   /   THE LAST SUMMER" size 18 color "#70e1db"
        text "SECOND\nSKIN" size 70 bold True color "#fff0d6"
        text "18+    /    Illustrated preview" size 16 color "#ffcb84"
        textbutton "Start" action Start()
        textbutton "Load" action ShowMenu("load")
        textbutton "Quit" action Quit(confirm=True)

screen say(who, what):
    window:
        id "window"
        background Solid("#091520f2")
        xfill True
        yalign 1.0
        ysize 240
        padding (85, 22)
        vbox:
            spacing 8
            text chapter_time size 15 color "#7cc5c0"
            if who:
                text who id "who" size 23 bold True
            text what id "what" size 25 xmaximum 1110
    hbox:
        xalign 0.97
        ypos 14
        spacing 10
        textbutton "Save" action ShowMenu("save") text_size 18 background Solid("#091520cc") text_color "#ffffff"
        textbutton "Load" action ShowMenu("load") text_size 18 background Solid("#091520cc") text_color "#ffffff"

screen choice(items):
    if decision == "What am I in the mood for?":
        hbox:
            pos (68,75)
            spacing 24
            add frame_art(26,560)
            add frame_art(28,560)
    vbox:
        xalign 0.5
        ycenter 475
        spacing 10
        frame:
            background Solid("#091520ed")
            padding (25,12)
            text decision size 25 bold True color "#ffcb84"
        for item in items:
            textbutton item.caption:
                action item.action
                xsize 820
                padding (25, 17)
                background Solid("#0b1b29f5")
                hover_background Solid("#156864")
                text_color "#ffefdc"
                text_size 24

label start:
    scene midnight
    $ player_name = renpy.input("What should we call you?", default="Alex", length=18, exclude="[]{}%").strip() or "Alex"
    call six_weeks from opening_six_weeks
    scene midnight
    return

screen input(prompt):
    vbox:
        align (0.5, 0.5)
        spacing 20
        text prompt color "#fff5e6" size 32
        input id "input" color "#70e1db" size 32
        text "Press Enter to continue" size 18 color "#ffcb84"

screen save():
    tag menu
    use slots(True)

screen load():
    tag menu
    use slots(False)

screen slots(saving):
    add Solid("#091520")
    vbox:
        align (0.5, 0.5)
        spacing 15
        text ("SAVE" if saving else "LOAD") size 32 color "#70e1db"
        for i in range(1, 7):
            $ stamp = FileTime(i, format="%b %d  %H:%M", empty="Empty")
            textbutton "Slot [i]     [stamp]" action (FileSave(i) if saving else FileLoad(i)) text_size 24
        textbutton "Return" action Return()
        if not main_menu:
            textbutton "Main menu" action MainMenu()
