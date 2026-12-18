label ch01_friday:
    centered "THE LAST SUMMER\nFriday   /   Six weeks until university"
    scene kitchen with dissolve
    "At eighteen, I've finally done something my father has been promising to do since I was nine."
    "I fixed the kitchen drawer."
    sis "Put it back."
    mc "It is back."
    sis "The squeak. That's how I know when Dad's getting into my chocolate."
    "She slides it in and out. The thing glides like a hearse."
    mc "How loud do you want it?"
    sis "Can you make it only go off after ten?"
    "I give this a good four seconds of serious thought before I catch her grinning."
    "My phone lights up. Jake's sent me a flyer for a graduation party."
    pal "Want to go?"
    mc "Who's going?"
    pal "People."
    mc "Ah. Shame."
    "I wait for the usual picture of a raccoon giving me the finger."
    pal "I kinda do want to go this time."
    "We've spent the last five Fridays rebuilding an old arcade stick. Tonight we were supposed to find out if I soldered the buttons backwards."
    menu:
        "Go with him for an hour.":
            $ friday = "party"
            mc "One hour. I'm putting it on a timer."
            scene midnight with dissolve
            "At the party I get stuck in a conversation about parking. I don't drive."
            "Fifty-eight minutes in, Jake finds me on the porch. He's got both our jackets."
            pal "You can stay if you want."
            mc "I would sooner eat mine."
            "We walk home the long way. He makes me promise to come over tomorrow for the first game."
        "Ask him to drop by afterward.":
            $ friday = "late"
            mc "Bring food on your way back. Something fried."
            scene desk with dissolve
            "He turns up at eleven with cold fries and a paper plate wrapped in foil."
            pal "Somebody's grandma made this. I told her about you."
            mc "What did you tell her?"
            pal "That you exist and you like pie. Don't panic."
            "We eat half of it. He leaves his jacket on my chair and texts me from the driveway to keep the rest for breakfast."
        "Keep tonight to myself. Offer Saturday instead.":
            $ friday = "solo"
            mc "Tomorrow? I'll have the stick ready by noon."
            pal "Deal. Don't play without me."
            scene desk with dissolve
            "I put on an album I haven't heard since winter and spend two hours getting the little green light to work."
            "For once, I get to hear the last song without Jake doing the guitar solo through his nose."
    scene desk with dissolve
    "Just before midnight, my phone buzzes. A message on that adults-only chat app I joined last week."
    "‘Please verify your email.’"
    mc "Good to hear from you too."
    "A week ago I spent twenty minutes on the bio. I still think it's funny."
    "‘I fix things around the house until somebody makes me stop.’"
    "I wonder how the exact same line would do with a woman's name above it."
    menu:
        "Try it for five minutes. Pick the first avatar.":
            "I tap the first woman in the list. The app suggests June. Sure. That works."
        "Leave it alone. Message someone as [player_name].":
            $ profile = "original"
            "Someone called Floor Seven has a bio that reads ‘In a dispute with the ceiling.’"
            mc "Have you tried talking to the floor above you? Sounds like you've got a mutual enemy."
            "I hit send before I can workshop the joke to death."
            jump ch01_saturday
    "By the time I find the delete button, there are six messages. Three identical heys, a request for a picture, a discount on sunglasses and this."
    stranger "How much to make my upstairs neighbor's treadmill quieter?"
    "I switch accounts. Same joke. Same punctuation. One very persistent email from customer support."
    "For a second I'm actually pissed off."
    "Then June gets another message and I catch myself smiling."
    menu:
        "Reply as June. ‘How attached is he to running?’":
            $ profile = "replied"
            stranger "Pretty attached. He did six miles during my job interview."
            "I start typing a question about the job. Then I look up at the name above my message."
            "I leave the question in drafts."
        "Mute the account and keep it.":
            $ profile = "muted"
            "I turn off notifications. Eleven minutes later I open the app to see if it worked."
            mc "Excellent experiment. Very scientific."
        "Delete June.":
            $ profile = "deleted"
            "The app asks what it could have done better."
            mc "Spread it around a little."
            "I confirm. My old profile looks exactly how I left it."
    jump ch01_saturday

label ch01_saturday:
    scene kitchen with dissolve
    "Saturday morning. The drawer squeaks."
    sis "Dad fixed it."
    if friday == "late":
        "I find a fork, cut the last slice of pie in half and send Jake a picture of his jacket wearing it like a bib."
    elif friday == "party":
        "Jake sends a picture of two controllers on his couch. He's labeled mine ‘PARKING AUTHORITY.’"
    else:
        "Jake asks if I played without him. I send him a picture of the intact strip of tape across the buttons."
    if profile == "muted":
        "My phone is quiet. I open June's inbox under the table anyway."
        "Twelve messages. I go straight to the treadmill one."
    elif profile == "deleted":
        "I open my own account and pick a profile with a picture of a badly repaired chair."
        "‘I have questions about that chair.’ My thumb hovers over Send."
    elif profile == "original":
        stranger "The floor above me is a treadmill enthusiast. Do you do house calls?"
        "One reply. I read it three times."
    else:
        stranger "Got the job, by the way."
        "I'd like to say congratulations. I'd also like to explain June before this gets any further."
    sis "You're smiling at your phone."
    mc "Dad put the drawer runner in backwards."
    sis "And he texted you about it?"
    "She waits. For the first time in my life, I wish the drawer were louder."
    return
