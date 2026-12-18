default couple = False
default investigate = False
default pressure = False
default returned_cream = False
default coffee = False
default chapter_time = ""
default decision = ""
label six_weeks:
    call screen chapter_card(1, "Six Weeks")
    $ chapter_time = "Sunday 11:38 PM"
    scene expression frame_art(1) as illustration with cut
    "Jake" "One more?"
    "[player_name]" "You said you had to get off at eleven."
    "Jake" "Yeah. That's why I'm asking you to say no."
    beat "[player_name] clicks READY."
    $ chapter_time = "Monday · 3:47 AM"
    scene expression frame_art(2) as illustration with cut
    beat "The last match ends. Jake yawns into his mic."
    "Jake" "All right. See you at one."
    "[player_name]" "Yeah, see you."
    beat "Jake disconnects. The computer fans wind down."
    "Four fucking hours."
    "We were two wins away from ranking up when we started."
    "Now we're six."
    "I'd play another one if he was still up."
    scene expression frame_art(3) as illustration with cut
    beat "[player_name] gets into bed. He opens a private tab on his phone."
    "I'm horny. I open my usual porn site and double-check the volume."
    scene expression frame_art(25) as illustration with cut
    "Zero. Good."
    $ decision = "What am I in the mood for?"
    menu:
        "The two women on the couch.":
            $ couple = False
            scene expression frame_art(26) as illustration with cut
            "I find the video with the two women on the couch. I've watched enough lesbian porn lately to know exactly where to skip to."
            scene expression frame_art(27) as illustration with cut
            "Nailed it. Right down to the second."
        "Try the couples video.":
            $ couple = True
            scene expression frame_art(28) as illustration with cut
            "I usually scroll right past the couples. Tonight I recognize a woman I like and tap the preview."
            scene expression frame_art(29) as illustration with cut
            "Holy shit. This guy's got a massive dick."
            scene expression frame_art(3) as illustration with cut
            "What the fuck would it feel like to have one that big?"
            scene expression frame_art(28) as illustration with cut
            "I let the preview run out, then open the video."
    scene expression frame_art(41) as illustration with cut
    beat "[player_name] settles against the headboard."
    scene expression still(42,1280) as illustration with cut
    pause
    scene expression still(28 if couple else 27,1280) as illustration with cut
    pause 0.7
    scene expression still(43,1280) as illustration with cut
    pause
    scene expression still(44,1280) as illustration with cut
    pause
    scene midnight with fade
    $ chapter_time = "4:23 AM"
    scene expression frame_art(56) as illustration with cut
    "I was gonna go straight to sleep after I jerked off. Somehow I've ended up watching the highlights of a game we lost an hour ago."
    "I send Jake the clip where he backs his car over the ball and knocks it into our own goal."
    "MESSAGE   ·   [player_name]" "found the problem"
    scene expression frame_art(23) as illustration with cut
    beat "[player_name] falls asleep with the phone facedown on the nightstand."
    scene midnight with fade
    $ chapter_time = "11:47 AM · [player_name]’s bedroom"
    scene expression frame_art(4) as illustration with cut
    beat "A phone vibrates against the wooden nightstand. [player_name] reaches out from under the covers."
    beat "A new email sits at the top of the lock screen."
    "MESSAGE   ·   University Housing" "Six weeks to move-in! Meet your roommate…"
    "I sit up. Finally."
    "MESSAGE   ·   University Housing" "…at one of our upcoming online mixers. Room assignments will be available later this summer."
    "Oh, fuck off."
    "I graduated two weeks ago. I've got six weeks left in a room of my own and then I'm sleeping three feet away from a guy I might have to meet on a group video call."
    "I hit the little trash can."
    $ chapter_time = "11:49 AM · Four notifications"
    "MESSAGE   ·   Mom   9:14 AM" "Good morning honey. Breakfast is downstairs."
    "MESSAGE   ·   Mom   10:36 AM" "Never mind. Lunch is in an hour."
    "MESSAGE   ·   Jake   11:22 AM" "bro are you alive"
    "MESSAGE   ·   Instagram   " "1 notification"
    scene expression frame_art(50) as illustration with cut
    "I open Instagram."
    scene expression frame_art(5) as illustration with cut
    beat "A beach photo fills the screen."
    scene expression frame_art(30) as illustration with cut
    "It's my ex, Megan. Some guy's got his arm around her waist. She's laughing so hard she's got her eyes shut."
    scene expression frame_art(5) as illustration with cut
    "I know that laugh. You get about half a second to get your drink out of the way."
    "MESSAGE   ·   Megan" "Two months with my favorite person <3"
    "Two months?"
    "We broke up three months ago."
    "I count it out on my fingers anyway."
    "Huh. A month."
    scene expression frame_art(50) as illustration with cut
    "I've had two girlfriends. Three weeks with the first one, almost two months with Megan. A few good make-out sessions between them."
    "I'm eighteen, I'm still a virgin and yeah, I'd like to get laid."
    scene expression frame_art(5) as illustration with cut
    "Right now I mostly want to see what this guy looks like without the sunglasses."
    $ decision = "Megan’s post"
    menu:
        "Check the guy’s profile":
            $ investigate = True
            "I tap on his username."
            scene expression frame_art(31) as illustration with cut
            "Daniel. Nineteen. Plays basketball."
            scene expression frame_art(6) as illustration with cut
            "There's a picture of them at a concert. Megan's wearing his jacket and the sleeves go about a foot past her hands."
            "Fuck, how tall is this guy?"
            "I scroll down looking for a full-length shot. I wanna see how much of that is shoes."
            scene expression frame_art(4) as illustration with cut
            "I try to remember if Megan ever put a picture of the two of us on her page."
            scene expression frame_art(32) as illustration with cut
            "She wanted to. There was one from the bowling alley where I had my eyes half shut. I made her promise she wouldn't post it."
            "I'd forgotten that part."
            scene expression frame_art(33) as illustration with cut
            "I get as far as his vacation pictures before I decide I've seen enough. I switch to Discord."
        "Close Instagram":
            $ investigate = False
            scene expression frame_art(4) as illustration with cut
            "His username's right there."
            "Last time I did this I ended up on some guy's mom's page looking at pictures of their dog."
            "I'm good."
            "I close Instagram and check what Jake wants."
    $ chapter_time = "11:56 AM · Discord"
    "MESSAGE   ·   Jake" "dude"
    "MESSAGE   ·   Jake" "ur actually dead aren't you"
    "MESSAGE   ·   [player_name]" "watch the clip"
    "MESSAGE   ·   Jake" "i did"
    "MESSAGE   ·   Jake" "who do you think knocked me into the ball"
    call screen replay_goal
    beat "[player_name] plays the clip again. A little orange car comes flying in from the left."
    "Ah. That's me."
    "MESSAGE   ·   [player_name]" "anyway you still picking me up at one"
    "MESSAGE   ·   Jake" "yeah. help me pick out a couple shirts and i'll take you to the record store"
    "MESSAGE   ·   [player_name]" "deal"
    "MESSAGE   ·   Jake" "my cousin might come"
    "I start typing an excuse. I've met his cousin twice. Both times I asked him how work was. Both times he told me he was unemployed."
    "MESSAGE   ·   Jake" "kidding"
    "MESSAGE   ·   [player_name]" "go fuck yourself"
    "MESSAGE   ·   Jake" "<3"
    scene expression frame_art(4) as illustration with cut
    "I've known Jake since elementary school. He's the only person I could spend four hours tanking my rank with and still want to see at lunch."
    "Mom (downstairs)" "[player_name]! Are you awake?!"
    "[player_name]" "YEAH!"
    "Mom" "THEN COME DOWN AND EAT!"
    "[player_name]" "I'M TAKING A SHOWER FIRST!"
    "I drag myself out of bed."
    scene midnight with fade
    call screen chapter_card(2, "The Mirror")
    $ chapter_time = "Monday 11:59 AM"
    scene expression frame_art(7) as illustration with cut
    beat "[player_name] pulls a clean towel from the linen closet. The bathroom door is shut. He turns the handle just as the shower starts."
    scene expression frame_art(34) as illustration with cut
    pause
    "Vanessa" "HEY!"
    scene expression frame_art(7) as illustration with cut
    beat "[player_name] lets go of the handle."
    "[player_name]" "Shit! Sorry, Van!"
    "Vanessa" "Knock, [player_name]!"
    "[player_name]" "I thought you locked it!"
    "Vanessa" "I DID."
    beat "The water stops. A click, then another. The handle turns freely both times."
    "Vanessa" "Oh, for fuck's sake."
    "I take a seat on the stairs with my towel over my knees. I can feel my ears getting hot."
    "[player_name]" "I'll tell Dad about the lock."
    "Vanessa" "You can leave out how we found out."
    "[player_name]" "Gladly."
    $ chapter_time = "12:06 PM · Upstairs bathroom"
    scene expression frame_art(8) as illustration with cut
    beat "Vanessa comes out in a robe, her hair still wet."
    "[player_name]" "Hey. Seriously, I'm sorry."
    "Vanessa" "I know. Just knock next time, okay?"
    "[player_name]" "Yeah."
    beat "She heads to her room. [player_name] hangs a hand towel over the outside handle and shuts the door."
    "My three-in-one's on the windowsill again. I put it back on the shelf between Vanessa's two conditioners."
    "One of them slides off. I catch it and put mine back on the windowsill."
    scene expression frame_art(9) as illustration with cut
    beat "Alone, [player_name] undresses for the shower and steps up to the mirror."
    "I wet my hands and push my hair back. One curl falls straight down the middle of my forehead again."
    "Actually, that looks pretty good."
    scene expression frame_art(45) as illustration with cut
    beat "[player_name] turns sideways to check the back."
    scene expression frame_art(35) as illustration with cut
    "There's a little more definition in my arms than I remember. Could be the light. I flex anyway."
    scene expression still(46,1280) as illustration with cut
    pause
    if investigate:
        scene expression frame_art(6) as illustration with cut
        "For a second I picture Megan in that guy's jacket again. I'm five seven. When she borrowed mine she had to roll the sleeves up exactly once."
    scene expression frame_art(9) as illustration with cut
    "I turn on the shower and glance down while the water warms up."
    if couple:
        scene expression frame_art(29) as illustration with cut
        "Last night's video pops into my head."
        scene expression frame_art(9) as illustration with cut
        "Okay, maybe half that size. I'd be pretty happy with half."
    scene expression frame_art(36) as illustration with cut
    "I know my dick's small."
    scene expression frame_art(45) as illustration with cut
    "Usually the only time I give a shit is when there's a chance somebody else is gonna see it."
    scene expression frame_art(9) as illustration with cut
    "Which, so far, has come up exactly once."
    "Megan had the house to herself that afternoon."
    scene expression frame_art(37) as illustration with cut
    "She'd texted me a picture of the two pizzas she'd bought. One of them was the disgusting barbecue chicken one she hated and I loved."
    scene expression frame_art(10) as illustration with cut
    "I wanted to go. I was halfway through tying my shoes when I started thinking about what might happen if I did."
    "Ten minutes later I was sitting on the stairs, one shoe on, telling her I'd already made plans with Jake."
    "I still remember what she wrote back."
    "Megan" "you could've told me before i went to the store"
    "Yeah. Fair enough."
    $ decision = "What got in my head that afternoon?"
    menu:
        "I was scared she'd judge my size.":
            $ pressure = False
            "I kept imagining her taking a look and going, “Oh.”"
            "Then a second later, “No, it's fine.”"
            "Meanwhile the only thing she'd actually asked me was whether I wanted garlic bread."
        "I thought I was supposed to know what I was doing.":
            $ pressure = True
            "In porn the guy always knows when to make a move. I was sitting there trying to figure out if “come over for pizza” meant sex."
            "And if it did, how the hell was I supposed to get from eating a slice to taking my pants off?"
    $ chapter_time = "12:09 PM · Shower"
    scene expression frame_art(9) as illustration with cut
    "I should've gone over and had the pizza. I could've figured out the rest when I got there."
    scene midnight with fade
    $ chapter_time = "12:18 PM · Bathroom"
    scene expression frame_art(11) as illustration with cut
    beat "[player_name] finishes showering and wipes the condensation from the mirror."
    "I smile at myself to check my teeth and the skin across my cheeks pulls tight."
    "Okay, maybe I should quit washing my face with the same stuff I use on my balls."
    scene expression frame_art(12) as illustration with cut
    beat "[player_name] picks up a little blue bottle by the sink."
    "I hold it up to the light. There's about a finger's worth left."
    $ decision = "Vanessa’s moisturizer"
    menu:
        "Try a little.":
            $ returned_cream = False
            scene expression frame_art(11) as illustration with cut
            "I squeeze a small amount onto my fingers and rub it into my face."
            "Cucumber. Huh."
            "By the time I get my shirt on, I can grin without feeling like my face is gonna crack."
        "Put it back.":
            $ returned_cream = True
            scene expression frame_art(12) as illustration with cut
            "That looks like the exact amount Vanessa would leave in there to get through tomorrow."
            "I put it back and go find a clean shirt."
    $ chapter_time = "12:23 PM · [player_name]’s bedroom"
    scene expression frame_art(13) as illustration with cut
    beat "[player_name] reaches for his wallet. On the desk beside it, a chessboard sits halfway through a game. A row of first-place trophies lines the shelf above it."
    "Hang on."
    beat "He slides a rook across the board. He tries a reply for Black, puts the pieces back and tries another."
    "Oh, that's fucking beautiful."
    "I've been playing chess since I was a kid. I've won a bunch of national tournaments. And it's taken me two days to figure out how a guy in a three-minute game beat me on Saturday."
    "I thought he'd hung his rook. Turns out the only way I could've saved the game was to leave the damn thing alone."
    scene expression frame_art(13) as illustration with cut
    beat "[player_name] takes a picture of the position."
    "Vanessa (outside)" "[player_name]! Mom's asking if you're coming downstairs or if she should give your food to me!"
    "[player_name]" "I'M COMING!"
    "I slip the record store gift card Jake got me for graduation into my wallet and head downstairs."
    scene midnight with fade
    call screen chapter_card(3, "Lunch")
    $ chapter_time = "Monday 12:25 PM"
    scene expression frame_art(14) as illustration with cut
    beat "Vanessa slides a plate across the kitchen table as I sit down. Mom's by the sink, rinsing out a coffee mug."
    "[player_name]" "Thanks, Van."
    "Vanessa" "Tell Dad about the lock while he's still here."
    scene expression frame_art(48) as illustration with cut
    beat "Mom nods toward a stack of empty moving boxes by the back door."
    "Mom" "Before I forget. Do you want me to pack your trophies?"
    "[player_name]" "For the dorm? Jesus, Mom. How big do you think it is?"
    "Mom" "Just the first one, then. The one you slept with."
    "[player_name]" "I was a kid."
    "Vanessa" "You made us put a seat belt on it."
    scene expression frame_art(14) as illustration with cut
    "[player_name]" "You were throwing shit in the back seat. I stand by that."
    "My mom, Laura, works mornings at a dentist's office. Mondays she has off. That's why we're having an actual meal at noon instead of each of us opening the fridge, looking at the same three things and closing it again."
    "Dad's home too. I can see the back doors of his work van open in the driveway."
    "[player_name]" "Dad! You got a minute before you go?"
    scene expression frame_art(15) as illustration with cut
    "My dad, Richard, comes in carrying a roll of electrical tape on his wrist. He washes his hands at the sink."
    "Dad" "Depends. What's it doing?"
    "[player_name]" "Bathroom door opens even when it's locked."
    scene expression frame_art(49) as illustration with cut
    "Dad" "How long's it been doing that?"
    beat "Vanessa looks straight at me."
    scene expression frame_art(15) as illustration with cut
    "[player_name]" "Hard to say."
    "Dad" "I'll do it after work. Actually, you free tomorrow? I could use a second pair of hands on a job."
    "[player_name]" "What time?"
    "Dad" "We'd leave here at six."
    "I take a bite so I have a legitimate reason to keep my mouth shut."
    "Mom" "You said you wanted some spending money for college."
    "[player_name]" "I do. I'm just working out whether it's worth going to bed in two hours."
    scene expression frame_art(51) as illustration with cut
    beat "Dad laughs. Mom doesn't."
    "Dad" "Let me know tonight. If you're coming, I can pay you for a full day."
    "Dad heads back to the van. I check what I've got left in my bank account. I could use that day's pay."
    scene expression frame_art(52) as illustration with cut
    "Vanessa" "Where are you going dressed like that?"
    "[player_name]" "What's wrong with this?"
    scene expression frame_art(38) as illustration with cut
    "Vanessa" "Nothing. You're wearing shoes. I figured you were going somewhere."
    scene expression frame_art(14) as illustration with cut
    "[player_name]" "Mall. Jake needs clothes."
    "Vanessa" "While you're there, can you get me the little blue bottle of face cream? I'm almost out. I'll send you the money."
    if not returned_cream:
        "[player_name]" "The one that smells like cucumber?"
        "Vanessa" "Yeah. How do you know what it smells like?"
        "[player_name]" "I tried a little. My face gets all tight after I shower."
        "Vanessa" "Oh, you can use it. Just don't stick your fingers in the jar next to it. That one actually costs money."
    if returned_cream:
        "[player_name]" "Send me a picture. There's like eight blue bottles in there."
        "Vanessa" "Fair."
    scene expression frame_art(12) as illustration with cut
    "MESSAGE   ·   Vanessa" "This one. Sent you the money."
    $ chapter_time = "12:58 PM · Front hall"
    scene expression frame_art(16) as illustration with cut
    beat "Two short taps on the horn outside."
    "Mom" "Tell Jake I said hi."
    "[player_name]" "I will."
    "[player_name]" "See you later!"
    call screen chapter_card(4, "The Mall")
    $ chapter_time = "Monday 1:34 PM"
    scene expression frame_art(17) as illustration with cut
    beat "Jake pulls the changing-room curtain back. He's wearing a blue shirt with the top button done up."
    "Jake" "What do you think?"
    "[player_name]" "You look like you're about to tell me my card got declined."
    scene expression frame_art(47) as illustration with cut
    beat "He undoes the button."
    "[player_name]" "Yeah, that's better. What's it for?"
    "Jake" "Campus IT desk. Video interview Wednesday."
    "[player_name]" "You got it? Dude, why didn't you say something last night?"
    "Jake" "I was gonna tell you when we ranked up."
    "We look at each other in the mirror."
    "[player_name]" "So tonight you wanna practice? I can do a pretty convincing impression of my dad trying to open a PDF."
    "Jake" "Actually, yeah. I'd like that."
    beat "He hands me his phone."
    "Jake" "Get a picture of this one for me? I wanna compare it to the other one."
    $ chapter_time = "2:11 PM · Outside the record store"
    scene expression frame_art(18) as illustration with cut
    beat "[player_name] slides a new record into his shopping bag alongside Vanessa's refill. Jake's leaning against a photo booth, staring at his phone."
    "Jake" "Hey. How the fuck is this a draw?"
    call screen diagram(False)
    beat "On Jake's screen, a lone black king sits in the corner. White has a queen and a king. Black to move."
    "[player_name]" "You're Black?"
    "Jake" "White. I had him."
    "[player_name]" "Okay. You're Black now. Where can you go?"
    beat "Jake's thumb hovers over the screen."
    "Jake" "Nowhere. That's why I won."
    "[player_name]" "Are you in check?"
    "Jake" "…Oh, fuck you."
    "[player_name]" "Me or the guy?"
    "Jake" "Both. How do I stop doing that?"
    call screen diagram(True)
    "We back up one move. I cover the analysis bar with my thumb. He finds the mate on his second try."
    "Jake" "How come you never explain it that fast when we're playing?"
    "[player_name]" "I like winning."
    scene expression frame_art(53) as illustration with cut
    beat "Jake pockets his phone and pulls back the curtain of the booth."
    "Jake" "Get in. We need a picture of you."
    "[player_name]" "What for?"
    "Jake" "When's the last time somebody took a decent one of you?"
    "[player_name]" "March."
    "Jake" "Without you holding a trophy."
    scene expression frame_art(19) as illustration with cut
    "I get in."
    scene expression still(54,1280) as illustration with flash
    pause 0.6
    scene expression still(20,1280) as illustration with flash
    pause 0.65
    scene expression still(55,1280) as illustration with flash
    pause 0.6
    scene expression frame_art(20) as illustration with cut
    beat "Four dollars buys us two strips. Jake leans out of frame on the third flash and leaves me looking straight into the lens, mid-laugh."
    scene expression frame_art(20) as illustration with cut
    "Jake" "There. Now you've got a decent picture for Common Room."
    "[player_name]" "What's Common Room?"
    "I tuck my strip into the record sleeve. Jake leads the way to the food court."
    $ chapter_time = "2:36 PM · Food court"
    scene expression frame_art(21) as illustration with cut
    beat "Jake slides his phone across the table. He's posted the two shirt pictures in a group for incoming students at our college."
    call screen poll
    "[player_name]" "You put these up twenty minutes ago. How have you got nine replies?"
    "Jake" "Seven of them are two guys arguing about whether I need a tie."
    "[player_name]" "And the other two?"
    "Jake" "Same girl. She sent me a message after."
    scene expression frame_art(39) as illustration with cut
    beat "He shows me the first line."
    "MESSAGE   ·   Liv" "okay i voted for the blue one but really i just wanted to ask if you're seeing anyone"
    scene expression frame_art(39) as illustration with cut
    "[player_name]" "Holy shit. She just came out and asked you?"
    scene expression frame_art(21) as illustration with cut
    "Jake" "Yeah. What do I say?"
    "[player_name]" "Do you like her?"
    "Jake" "Yeah."
    "[player_name]" "Then put the phone down so I can finish eating without watching you type “haha” and delete it again."
    scene expression frame_art(58) as illustration with cut
    beat "He laughs and pulls his phone back."
    "I can think of about a dozen ways I'd answer that message."
    "I can't remember the last time anyone sent me one like it."
    "On the way home I download Common Room."
    beat "Two texts before I put my phone away."
    "MESSAGE   ·   [player_name] to Dad" "i'm in for tomorrow if you're buying breakfast"
    "MESSAGE   ·   Dad" "Deal. In the van at six."
    call screen chapter_card(5, "Thin Walls")
    $ chapter_time = "Monday 9:42 PM"
    scene expression frame_art(57) as illustration with cut
    beat "On the monitor, Jake is halfway through explaining how he'd help a student who'd forgotten a password."
    "[player_name]" "You keep saying “obviously.”"
    "Jake" "Do I?"
    "[player_name]" "Four times. If I knew how to do it, I wouldn't be calling you."
    "Jake" "Okay. How'd you know what I was stuck on earlier? With the draw?"
    "[player_name]" "I didn't. I asked you to show me a move."
    scene expression frame_art(22) as illustration with cut
    beat "Jake looks down at his notes."
    "Jake" "Right. So I could ask what they see on the screen."
    "Jake" "Shit. Okay. Ask me again."
    scene expression frame_art(59) as illustration with cut
    "We go through it twice more. By the end he's talking to me like a human being."
    "Jake" "Same time tomorrow?"
    "[player_name]" "Make it eight? I'm working with Dad tomorrow. I'll probably be dead by nine."
    "Jake" "You agreed to that?"
    "[player_name]" "Yeah. I want a pair of decent speakers for my dorm. He's picking up breakfast, too."
    "We sign off. I set my alarm for 5:15 and leave my phone on the desk."
    $ chapter_time = "10:18 PM · Lights out"
    scene expression frame_art(23) as illustration with cut
    "I'm almost asleep when something bumps against the wall behind my head."
    "Then again."
    "Mom shushes Dad. He laughs. I realize my parents are having sex and get out of bed so fast I step on the plug of my laptop charger."
    "[player_name]" "Ow. Fuck."
    scene expression frame_art(57) as illustration with cut
    beat "[player_name] grabs his headphones. Rain sounds. Volume up."
    "Six weeks until I move out."
    "Then I'm sharing a room with somebody whose last name I don't even know yet."
    "I open the college housing page to see if they've finally assigned me a roommate. Still blank. Right next to it is the tab where I started filling out my Common Room profile this afternoon."
    beat "The cursor blinks in the empty bio box."
    scene expression frame_art(20) as illustration with cut
    "I grab my phone off the desk and take a picture of the third shot from today's strip. It takes a couple tries to get the glare off it."
    beat "The photo loads. For once I don't zoom in to see what's wrong with my face."
    $ decision = "What goes in the bio?"
    menu:
        "Keep it casual.":
            $ coffee = False
            "MESSAGE   ·   [player_name] · 18" "I play tournament chess and spend way too much money on records. Anyone know a good place to buy used vinyl near campus?"
            "I had “national tournaments” in the first draft. If somebody asks, I'll tell them."
        "Give somebody an opening.":
            $ coffee = True
            "MESSAGE   ·   [player_name] · 18" "Teach me your favorite game. Loser buys coffee. Fair warning, if you pick chess I'm getting the expensive one."
            "I almost take out the coffee part."
            "Fuck it. That's the whole point."
    $ chapter_time = "10:32 PM · Common Room"
    "I set my profile to public and hit Save."
    "For about five minutes I scroll through the incoming students group. There's a guy looking for a drummer and a girl selling a mini fridge that apparently has to be picked up tonight."
    scene expression frame_art(40) as illustration with cut
    call screen profile_view
    "I check my inbox. Empty."
    if not coffee:
        "I find an old thread about record stores. The closest one's two bus rides away. I leave the question up in case somebody knows a better one."
    if coffee:
        "I check what the campus café charges for a large iced mocha. Six fucking dollars. Whoever takes me up on this better pick chess."
    call screen poll
    "I go back to Jake's post. Both shirts are blue."
    beat "[player_name] opens Discord."
    "MESSAGE   ·   [player_name]" "she didn't even tell you which shirt"
    "MESSAGE   ·   Jake" "i know"
    "MESSAGE   ·   Jake" "we're getting coffee thursday"
    "I grin. Good for him."
    "MESSAGE   ·   [player_name]" "wear the blue one"
    beat "Jake sends a middle finger. I close the laptop."
    scene expression frame_art(24) as illustration with cut
    "Halfway through brushing my teeth, I realize what I liked about that message from Liv."
    "For once I'd like to be the guy who gets to say yes."
    scene midnight with fade
    centered "End of Monday\nThe Last Summer   /   01"
    return
