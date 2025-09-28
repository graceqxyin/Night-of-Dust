# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define gj = Character("General Jaehrim")
define j = Character("Jaehrim")
define s = Character("Sammy")
define e = Character("Ellis")
define d = Character("Dylan")

# The game starts here.
#{cps=1}
label start:
    scene bg instructions with fade
    pause 5
    scene bg start with fade
    pause 3

    # Dylan: 
    scene bg outside with fade:
        zoom 8
    show d normal at left:
        xzoom -1.0
    d "{cps=35}Ellis, I know it must be tough meeting other people's expectations..."
    show e normal at right
    d "{cps=35}Especially since you're this world's prophesied saviour..."
    d "{cps=35}Stay alive no matter what happens, {cps=20}alright?"
    scene bg outside:
        zoom 8
    show gj normal at left:
        xzoom -1.0
    gj "{cps=35}All units, prepare for combat!"
    show s normal at right
    s "{cps=35}Yes, sir!"

    scene bg outside:
        zoom 8
    show e normal at left:
        xzoom -1.0
    show d normal at right
    e "{cps=35}I-i'll try my best to, Dylan"
    scene bg outside:
        zoom 8
    show gj normal at right
    gj "{cps=35}Ellis! Stay at the back! Dylan will take the front with me!"
    show s normal at left:
        xzoom -1.0
    s "{cps=35}Hostile spotted at 1 o'clock!"

    ##The wolf is sleeping peacefully
    scene bg wolfsleep:
        zoom 1.1
    #Scene2_Dogfight

    #Ellis (scared): ... 
    show e normal at left:
        xzoom -1.0
    e "{cps=35}(scared)..."
    show gj normal at right
    gj "{cps=35}Ambush formation. Move on my signal!"

    ##Jaehrim dashes forwards and slices the wold down the side
    scene bg wolfaggro:
        zoom 2
    pause 1
    scene bg jaehrimslash1 with vpunch:
        zoom 2.1
    pause 2
    scene bg wolfroar1 with hpunch:
        zoom 2.1

    gj "{cps=35}Sammy!{/cps} {w=0.5}Cover fire now!"
    scene bg sammyshoot with vpunch:
        zoom 2.1
    s "{cps=35}Yes sir!"
    ##Sammy prepares a shot and one of the wolf's eyes go out
    scene bg wolfshot with hpunch:
        zoom 2.1
    pause 2
    ##The wolf growls and charges at Sammy

    scene bg dylanslam with vpunch:
        zoom 2.1
    d "{cps=35}I got it!"

    ##Jaehrim stabs the wolf from the side
    scene bg jaehrimslash2 with vpunch:
        zoom 1.1
    pause 2
    ##Wolf roars and twists around (comic panels)
    scene bg wolfroar2 with vpunch:
        zoom 1.1
    pause 2


    #Scene3_Firstblood

    ##Dylan touches his face, there's blood on his hand	
    scene bg maskbreak
    s "{cps=35}Dylan! Your mask!"
    d "{cps=10}Ah... {cps=35}it's broken."
    s "{cps=35}The air is poisonous here! You should retreat for now."
    d "{cps=35}I can't... we've lost so many people already... {w=1}don't worry about me, focus on killing this thing faster!"
    s "{cps=20}Right..." #unsure
    show gj normal at left with vpunch:
        xzoom -1.0
    gj "{cps=35}Ellis, move!!" # with vpunch and shake

    ##The wolf lunges at Ellis but then Sammy jumps in
    scene bg wolflunge with hpunch:
        zoom 1.1
    pause 2
    scene bg ellisscared:
        zoom 1.1
    pause 2
    scene bg sammyjump with vpunch:
        zoom 1.1
    pause 2
    ##The wolf rips Sammy from stomach to thigh 
    scene bg sammyhurt:
        zoom 1.1
    pause 2
    scene bg sammyhurt2:
        zoom 1.1
    ##Dylan rushes the wolf and slams it back with his shield
    gj "{cps=35}Ellis, Sammy is down! Get him!"

    #Scene4_Doublekill

    #Bg changes to dying Sammy with Ellis holding him
    scene bg sammydead:
        zoom 1.1
    s "Thanks Ellis.... But don't waste your breath on me. Heh. *coughs blood*. I never wanted to be in the military anyways"
    scene bg ellissammydeath:
        zoom 1.1
    e "What...? But you're the best marksman I've ever seen...."
    scene bg sammydead:
        zoom 1.1
    s "{cps=20}Don't flatter {size=*0.85}a dying {size=*0.7}man..."
    s "{cps=20}{size=*0.85}Y'know..."
    s "{cps=20}{size=*0.85}I've always wanted to get married..."
    s "{cps=20}{size=*0.85}Maybe I'd live to find the one..."
    s "{cps=10}{size=*0.85}Must be nice... {size=*0.7}being in love..."

    ##Dylan crouches down beside Sammy

    s "{cps=10}{size=*0.85}...I hope I find love in {size=*0.7}my next {size=*0.6}life..."
    scene bg sammydead:
        zoom 1.1
    pause 0.5
    d "{cps=20}Sammy was a good man..."
    scene bg ellisscared2:
        zoom 2.1
    e "{cps=35}Sammy...!" #heartbroken

    ##Dylan starts coughing
    scene bg dylanblood:
        zoom 2.1
    d "{cps=10}Sh*t.... The air..." #ADD SHAKY TEXT
    scene bg dylanblood2:
        zoom 1.1
    e "{cps=35}T-take Sammy's gas mask!"
    d "{cps=10} ---" #choking
    d "{cps=20}I think it's too late for me{cps=10}..."
    e "{cps=20}Stop! Dylan! Not you too!"
    d "{cps=20}Sorry Ellis.... I always thought of you as part of my family too, y'know?"
    d "{cps=20}Say hi to Aven, Mei-mei, and Sierra for me, alright?"

    e "{cps=35}No, Dylan! You should say hi to them yourself!"  
    scene bg dylandead1:
        zoom 2.1
    d "{cps=10}....." #dead but with a smile
    e "{cps=20}...Dylan...!"

    #Scene5_GentleNight

    #Jaehrim shows up, leaning on the machine, bleeding
    scene bg jaehrimappear
    show gj normal at left:
        xzoom -1.0
    gj "{cps=35}Ellis! Everything alright back here?"
    show e normal at right
    e "{cps=35}... I-"
    gj "{cps=35}Are you unhurt?"
    e "{cps=35}...."
    e "{cps=35}....yes."
    gj "{cps=35}Good."
    e "{cps=35}Is the monster subdued...?"

    ##The wolf loom over Jaehrim, a spear through it's head
    scene bg wolfoverjaehrim:
            zoom 2.1
    gj "{cps=20}yes, it's dead." 

    ##Jaehrim stares into the camera | a huge claw sticks out of Jaehrim's stomach
    scene bg jaehrimstab with hpunch:
            zoom 2.1
    pause 2
    gj "{cps=35}oh..."
    e "{cps=35}General!"
    gj "{cps=10}Ellis... {w=1}Run..."
    pause 1
    scene bg jaehrimfling: #CHEKC THIS LATER
        zoom 2.1
    pause 2
    ##The wolf flings jaehrim to the other side of the room | a dark red trail on the wall leads to Jaehri'm limp body

    scene bg jaehrimdead:
            zoom 2.1
    gj "{cps=20}...You've always wanted to know my name, right?"
    
    ##Dawn's light casts itself over Jaehrim's eyes and bloodied face (bg)

    j "{cps=10}It's Jaehrim..."

    show e normal at right
    e "{cps=20}No.... this can't be happening...."

    ##Do not go gentle into that good night
    scene bg poem1 with fade
    j "{cps=10}........"
    scene bg jaehrimdead2 with fade:
            zoom 2.1
    j "{cps=20}...Don't cry... smile for me"

    ##Old age should burn and rave at close of day
    scene bg poem2 with fade
    pause 2
    scene bg jaehrimdead2 with fade:
            zoom 2.1
    j "{cps=20}...The stars.... are beautiful tonight"
    scene bg elliseyes with fade:
            zoom 2.1
    pause 2
    e "{cps=20}...!"
    scene bg jaehrimdead3 with fade:
            zoom 2.1
    pause 1
    ##Ellis's eyes are full of stars
    ##Rage, rage against the dying of the light.
    scene bg poem3 with fade
    pause 2
    scene bg black with fade
    pause 3
    scene bg ellisanger with vpunch:
            zoom 2.1
    scene bg black
    pause 2
    scene bg ellisanger with hpunch:
            zoom 2.1
    scene bg black
    pause 0.5
    scene bg ellisanger with vpunch:
            zoom 2.1
    scene bg black
    pause 5
    ##Ellis anger, flashes with static sounds
    scene bg end with fade
    pause 3
return