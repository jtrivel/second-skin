define config.check_conflicting_properties = True
define config.name = "Second Skin"
define config.version = "0.9"
define config.save_directory = "SecondSkin-SixWeeks"
define config.screen_width = 1280
define config.screen_height = 720
define config.window = "auto"
image kitchen = Transform("stills/alex_08.png", zoom=1.022, yalign=0.0)
image desk = Transform("stills/alex_03.png", xysize=(1280, 720))
image midnight = Solid("#10212c")

define headline = "fonts/anton-Anton-Regular.ttf"
define heavy = "fonts/lato-Lato-Bold.ttf"
define config.thumbnail_width = 288
define config.thumbnail_height = 162
define config.enter_transition = Dissolve(.18)
define config.exit_transition = Dissolve(.18)
define config.intra_transition = Dissolve(.12)
define config.game_menu_action = ShowMenu("preferences")
default preferences.text_cps = 0

style default:
    font "fonts/lato-Lato-Regular.ttf"
    color "#fff3db"
style button_text:
    font heavy
    color "#fff3db"
    hover_color "#ff794e"
    selected_color "#89e3ce"
    insensitive_color "#687782"
    size 21

transform rise_in(delay=0):
    alpha 0.0
    yoffset 18
    pause delay
    easeout .32 alpha 1.0 yoffset 0

transform drift:
    align (.5,.5)
    zoom 1.0
    ease 16.0 zoom 1.045
    ease 16.0 zoom 1.0
    repeat

transform accent:
    xzoom 0.01
    easeout .45 xzoom 1.0

transform hint_pulse:
    alpha .65
    ease .9 alpha 1.
    ease .9 alpha .65
    repeat

label main_menu:
    call screen main_menu
    return

screen main_menu():
    tag menu
    add Solid("#09121d")
    add still(1,1280) at drift
    add Solid("#08121c") xsize 458
    add Solid("#ff643d") xpos 458 xsize 6
    add Solid("#ff643d") pos (56,63) xysize (52,5) at accent
    text "THE LAST SUMMER    /    01" font heavy size 16 kerning 2.0 pos (56,87) color "#86dbc9"
    text "SECOND" font headline size 119 color "#fff2d4" pos (51,112) at rise_in()
    text "SKIN" font headline size 119 color "#ff643d" pos (51,237) at rise_in(.08)
    vbox:
        pos (56,427)
        spacing 9
        at rise_in(.16)
        textbutton "Start game    ›":
            action Start()
            background Solid("#ff643d")
            hover_background Solid("#ff9269")
            padding (22,11)
            xsize 322
            text_color "#091520"
            text_hover_color "#091520"
            text_size 23
        textbutton "Load game" action ShowMenu("load")
        textbutton "Settings" action ShowMenu("preferences")
        textbutton "Quit" action Quit(confirm=True)
    text "18+    /    PREVIEW     [config.version]" pos (56,666) font heavy size 15 kerning 1.5 color "#9caab4"

screen say(who, what):
    add Solid("#ff643d") pos (66,540) xysize (78,4)
    window:
        id "window"
        background Solid("#091520f2")
        xfill True
        yalign 1.0
        ysize 180
        padding (66, 14)
        vbox:
            spacing 4
            text chapter_time font heavy size 16 color "#7cc5c0"
            if who:
                text who id "who" font heavy size 23 color "#ff916c"
            text what id "what" size 24 xmaximum 1130
    text "›" pos (1225,656) size 36 color "#ff865d" at hint_pulse
    if renpy.showing("illustration"):
        key "K_v" action Show("full_frame")
        textbutton "View  ·  V" action Show("full_frame") xpos 20 ypos 18 text_size 18
    vbox:
        xpos 1145
        ypos 18
        spacing 11
        textbutton "Save" action ShowMenu("save") text_size 18
        textbutton "Load" action ShowMenu("load") text_size 18
        textbutton "Settings" action ShowMenu("preferences") text_size 18

screen choice(items):
    add Solid("#06121c88")
    if decision == "What am I in the mood for?":
        hbox:
            pos (68,28)
            spacing 24
            add frame_art(26,560)
            add frame_art(28,560)
    vbox:
        xalign 0.5
        at rise_in()
        ycenter 505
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
                hover_background Solid("#175751")
                text_color "#ffefdc"
                text_hover_color "#ffffff"
                text_size 24

label start:
    scene midnight
    $ player_name = renpy.input("What should we call you? (Enter for Alex)", default="", length=18, exclude="[]{}%").strip() or "Alex"
    call six_weeks from opening_six_weeks
    scene midnight
    return

screen input(prompt):
    add still(1,1280)
    add Solid("#07131cdd")
    vbox:
        align (.5,.5)
        spacing 18
        at rise_in()
        text "CHAPTER  01     /     THE LAST SUMMER" font heavy size 16 kerning 2 color "#86dbc9"
        text "YOUR NAME" font headline size 68
        text prompt size 24
        frame:
            background Solid("#142838")
            padding (18,14)
            xsize 540
            input id "input" size 30 color "#fff3db"
        add Solid("#ff643d") xysize (540,4) at accent
        text "Press Enter to continue" size 18

screen save():
    tag menu
    use slots(True)

screen load():
    tag menu
    use slots(False)

screen slots(saving):
    add Solid("#0b1722")
    vbox:
        pos (145,35)
        spacing 14
        at rise_in()
        text ("SAVE GAME" if saving else "LOAD GAME") font headline size 54
        grid 3 2:
            spacing 16
            for i in range(1, 7):
                $ stamp = FileTime(i, format="%b %d  %H:%M", empty="Empty")
                button:
                    action (FileSave(i) if saving else FileLoad(i))
                    background Solid("#172b39")
                    hover_background Solid("#245954")
                    padding (14,12)
                    vbox:
                        spacing 6
                        add FileScreenshot(i) xysize (288,162)
                        text "0[i]      [stamp]" font heavy size 18
        hbox:
            spacing 36
            textbutton "Return" action Return()
            if not main_menu:
                textbutton "Main menu" action MainMenu()

screen preferences():
    tag menu
    add still(1,1280)
    add Solid("#07131cef")
    vbox:
        pos (120,54)
        spacing 22
        at rise_in()
        text "SETTINGS" font headline size 64
        add Solid("#ff643d") xysize (116,5) at accent
        hbox:
            spacing 28
            text "Display" font heavy size 22 min_width 200 color "#86dbc9"
            textbutton "Window" action Preference("display", "window")
            textbutton "Full screen" action Preference("display", "fullscreen")
        hbox:
            spacing 28
            text "Dialogue" font heavy size 22 min_width 200 color "#86dbc9"
            textbutton "Instant" action Preference("text speed", 0)
            textbutton "Fast" action Preference("text speed", 65)
            textbutton "Relaxed" action Preference("text speed", 32)
        hbox:
            spacing 28
            text "Transitions" font heavy size 22 min_width 200 color "#86dbc9"
            textbutton "On" action Preference("transitions", "all")
            textbutton "Off" action Preference("transitions", "none")
        null height 8
        text "Click or Space to advance. Scroll up to go back." size 21
        text "Press V during dialogue to see the full picture. Click to return." size 21
        text "Esc opens settings. F toggles full screen." size 21
        hbox:
            spacing 32
            textbutton "Return" action Return()
            if not main_menu:
                textbutton "Save" action ShowMenu("save")
                textbutton "Load" action ShowMenu("load")
                textbutton "Main menu" action MainMenu()

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#040c14df")
    frame:
        align (.5,.5)
        background Solid("#162937")
        padding (50,40)
        vbox:
            spacing 25
            text message size 25 xmaximum 640
            hbox:
                spacing 45
                textbutton "Yes" action yes_action
                textbutton "No" action no_action
    key "game_menu" action no_action
