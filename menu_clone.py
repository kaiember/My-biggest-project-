import random

# Data
num1 =  10
num2 = 60
running = True
subjects = {
    "biology🦠": ["Cell structure🧬", "Classification of living things👥🦠", "Basic ecological comcept🌈🌄", "Biomes🌄","adaptation & population👥👭","Food chain⛓️ & food web🕸️","Food production/storage 🌾🏛️","Micro organisms🦠🔬","Reproduction👩‍❤️‍👩🤰🤱"],
    "physics🔭": ["Measurement📏📐", "Istance & displacement📈", "Scalar & vector quantity", "Energy, work & power","Heat energy, temperature🌡️ & measurement📏","EXPANSITIVITY🏀","Heat transfer🌡️ , production of electric charges⚡a, field comcept👩‍🏫","Electricity⚡ & ohm's law👩‍⚖️","particular nature of matter〽️🔬","Surface tension, Eelastic properties of solid🍞"],
    "chemistry🧪👨‍🔬": ["Nature of matter🌄🧪", " Mole comcept👩‍🏫,Relative molecular mass(RMM), Relative atomic mass(RAM) \n,Empirical/molecular formula & chemical equation","Law👩‍⚖️ of chemical combination, \n kinetic theory of matter👩‍🏫🧪", "Acids, Bases & salts", "PH scale🧪","Carbon and it's compound💎\n Trioxocarbonate IV \n Hydrocarbon"],
    "economics📈📉": ["Demand & Supply", "Inflation", "Basic concept of ecnomics📈 \n Opportunity Cost💲", "Data collection and presentation🛒📈","Theory of prouction🏭","Land🌍 \n Division of labour👨‍💼👷‍♂️ \n scale of production📈🏭","firm & industry🏭 \n business organisation💼🏢","joint stock companies💹","Distribution🚚","Money💰, financial industries💰🏢","concept of demand🎁 and supply🚚","Agricultute 🧺🚜 \n mining⛏️"],
    "maths🧮": ["simplify🤝", "Statistics📊", " sets🔄", "Quadratic equations🔠🔢","Subject of the formula👏","Grouped data👥📈"," Logarithms 🔦& anti Logarithms🔦"],
    "english👩‍🏫": ["Grammar", "Essay writing✍️", "Poetry", "Comprehension"],
    "PYTHON🐍": ["Loops", "Functions", "Lists & Tuples", "Dictionaries"],
    "civic⚖️": ["Rights & Duties", "Constitution", "Government", "Law & Order"],
    "F.maths♾️": ["sets{}", "Functions❎","mappy \n compsite function🗺️","Sequence & series🔢 \n linear sequence or arithmetric progerssion(ap)🔢 \n Geometric progression🔢", "flow chart📉 \n surds", "Cartesian co-ordinates📉 \n mid point📉 \n Gradent📉"]
  
}

extras = [
    "CLEANAING🧹", "MUSIC🎧", "MEDITATE🧘‍♂️", "AMBIDEXTROUS✍️", 
    "WORKOUT🏋️", "FLIPS🤸", "MENTAL MATH🧠🔢", "SCRIPTURE🕋🎧", " READING 📚 "
    
    
    "TYPING⌨️", "INTRODUCTION TO CHEMISTRY⚗️","INTRODUCTION TO BIOLOGY🧫🧬"
]

phrases = [
    "No pain❌ No gain💪",
    "Stay hungry🍽️ Stay foolish🧠",
    "Dream big🌌 Work hard⚡",
    "Push harder🏋️ Break limits🚀",
    "Believe✨ Achieve🏆",
    "Grind now⏳ Shine later🌟",
    "Hustle💼 Heart❤️",
    "Fall down7️⃣ Get up8️⃣",
    "Wake up🌅 Kick ass🔥 Repeat🔁",
    "Small steps👣 Big results📈",
    "Mindset🧠 Over matter💥",
    "Discipline📅 Equals freedom🕊️",
    "Focus🎯 Don’t quit🚫",
    "Work in silence🤫 Let success speak📢",
    "Consistency🔑 Beats talent⭐",
    "Train insane💀 Or remain the same😴",
    "Winners🏆 Never quit🚫",
    "Make it happen⚡",
    "Stay strong🛡️ Keep going➡️",
    "Pain⏱️ Temporary, Pride🏅 Forever",
    "Trust the process🔄",
    "Sweat today💦 Smile tomorrow😊",
    "Losers complain😩 Winners train🏋️",
    "More effort💯 Less excuses🙅",
    "Turn dreams💭 Into plans📝",
    "Action🔥 Beats intention🧩",
    "Sacrifice now⚔️ Success later👑",
    "Do it scared😱 Do it anyway⚡",
    "Courage🦁 Over comfort🛋️",
    "Better sore😣 Than sorry😔",
    "Hard work🔨 Beats luck🍀",
    "Never settle⛔ Keep rising📈",
    "Fail forward➡️ Learn faster📚",
    "Risk it🎲 Or lose it❌",
    "Discomfort🔥 Creates growth🌱",
    "Work smart🧠 Work hard💪",
    "Stay focused👀 Stay driven🚗",
    "Strength💪 In struggle🌀",
    "Be unstoppable🚀",
    "Motivation⚡ Gets you started🏁",
    "Discipline📅 Keeps you going➡️",
    "Energy🔋 Flows where focus🎯 goes",
    "Stop wishing🤲 Start doing🔥",
    "Be legendary🏰 Not ordinary📦",
    "Do more➕ Talk less🔇",
    "Your future🚀 Needs your hustle💼",
    "Success🌟 Loves preparation📚",
    "Stay positive➕ Work hard⚡",
    "Fear is a liar😈",
    "Be relentless🐺",
    "Stay the course🛤️",
    "Don’t stop⛔ Keep climbing🧗",
    "Rise🌅 Grind⚙️",
    "Keep pushing➡️ Keep growing🌱",
    "Dream it💭 Do it🔥",
    "Sweat is fat crying😂",
    "Storms🌩️ Make strong sailors⚓",
    "Excuses🚫 Don’t burn calories🔥",
    "You vs You👊",
    "Doubt kills❌ Dreams🌌",
    "Turn pain😣 Into power⚡",
    "Better today📅 Than yesterday📆",
    "Sacrifice now🕰️ Shine later🌟",
    "Don’t wish⭐ Work for it🔨",
    "Push past limits🚀",
    "Stay resilient🦾",
    "Be the change🔄",
    "Hustle now💼 Rest later🛌",
    "Fail fast⚡ Learn faster📚",
    "Winners🏆 Focus on winning🎯",
    "Set goals🎯 Smash them💥",
    "Don’t quit🚫 Commit✅",
    "Fuel🔥 Your fire🔥",
    "Progress📈 Not perfection👌",
    "Every rep🏋️ Counts🔢",
    "Sweat💦 Sacrifice⚔️ Success👑",
    "One more rep➕",
    "Stay disciplined📅",
    "Fight for it🥊",
    "Dream. Dare. Do.🔥",
    "No limits🚫 Just grind⚙️",
    "Hard times💢 Build strength🛡️",
    "Get up⏫ Show up👊",
    "Never back down⛔",
    "No shortcuts🚫 Just work🔨",
    "Stay in beast mode🐯",
    "Do epic💥 Things⭐",
    "Grind harder⚡ Shine brighter☀️",
    "Your only limit🚫 Is you🫵",
    "Stay fearless🦁",
    "Keep hustling💼",
    "Suffer now😣 Live strong🏆",
    "Focus on progress📈",
    "Winners📣 Work silently🤫",
    "Keep fighting🥋",
    "Level up🎮 Life⚡",
    "Be bold🔥 Be brave🛡️",
    "Pain fuels🔥 Growth🌱",
    "Work hard💪 Stay humble🙏",
    "Grind never stops🔁",
    "Stay tough🧱 Stay true💎",
    "Chase greatness🏃💨",
    "One day📅 Or day one1️⃣ You decide🫵",
    "NO PAIN❌ NO GAIN💪",
    "ONE DAY, YOUR FUTURE SELF WILL THANK YOU👩‍💻",
    "THANKS FOR INVESTING👨‍🎓",
    "CAN'T AFFORD TO LOSE THIS OPPORTUNITY✍️",
    "UNTIL YOU REALIZE IT FEELS SO GOOD🙈",
    "I AM SO GOING TO BE A GENIUS🚀",
    "NO TIME TO CHECK TIME🔥",
    "LET'S GET STARTED⚡",
    "PERFECT🤏",
    "LET'S GOOOOOO!🏭",
    "PEACE!✌️",
    "GOODLUCK🍀",
    "HO LEE SHEET, I LIKE THIS ONE🙆",
    "INNER PEACE🧖",
    # Additions
    "Legends are built in silence🤫⚒️",
    "Comfort kills growth💤🔥",
    "Stay addicted to progress📈",
    "Discipline > Motivation✅",
    "Be rare💎 Be real🫵",
    "Excuses don’t lift weights🏋️🚫",
    "Slow progress⚡ Is still progress➡️",
    "Your future self is watching👀",
    "The grind owes you nothing❌",
    "Hard work is the flex💪🔥",
    "Stars✨ Can’t shine without darkness🌑",
    "Keep moving🚶 Even if slow🐢",
    "Sacrifice is the down payment💰 For success👑",
    "Talent starts fights🥊 Grit wins wars⚔️",
    "Success = Discipline📅 x Consistency🔁",
    "Be addicted to improvement🧩",
    "Comfort zones🚪 = Dead zones💀",
    "Nothing works unless YOU do🫵⚡",
    "Your grind will be your story📖",
    "Dream without action❌ = Fantasy💭",
    "Fear less😨 Do more🔥",
    "You didn’t come this far🚀 To only come this far⛔",
    "Mind over mood🧠➡️❤️",
    "Excuses don’t pay bills💵",
    "Consistency creates miracles✨",
    "Pain teaches lessons📚",
    "Grind now💼 Glow forever🌟",
    "Outwork your yesterday⏳",
    "Earned > Given✅",
    "Prove them wrong❌ Show yourself right✅",
    # NEW batch to reach 200
    "Be the lion🦁 Not the sheep🐑",
    "Success tastes sweeter after struggle🍯",
    "Patience⏳ Builds empires🏰",
    "No retreat⛔ Only advance➡️",
    "Pain today😣 Power tomorrow⚡",
    "Losers snooze😴 Winners move🚀",
    "Your grind scares the lazy😱",
    "Be a warrior⚔️ Not a worrier😟",
    "Results > Excuses✅",
    "Keep your eyes👀 On the prize🏆",
    "One rep at a time🏋️",
    "Effort never lies💯",
    "Pain sharpens steel⚔️",
    "Stay hungry🔥 Stay humble🙏",
    "Earn respect🤝 Don’t demand it🚫",
    "Fall hard💢 Rise harder📈",
    "Excuses weigh more than iron🏋️",
    "Sacrifice short-term😓 For long-term🌟",
    "Greatness requires grit💎",
    "Progress is progress➡️ No matter how small👣",
    "Don’t be average📉 Be savage🔥",
    "Push till your idols👑 Become rivals⚔️",
    "Effort is free💯 Excuses are costly💸",
    "Discipline creates destiny📅➡️👑",
    "Every setback⬇️ Sets up a comeback⬆️",
    "Doubt me❌ Watch me✅",
    "Hard work talks louder📢 Than luck🍀",
    "Persistence beats resistance⛰️",
    "Keep sweating💦 Keep winning🏆",
    "No excuses🚫 Just execution⚡",
    "Fall. Learn. Rise. Repeat🔁",
    "Hustle until👊 Haters ask if you’re hiring💼",
    "Comfort zones = Poverty traps💀",
    "Winners sacrifice what others won’t🙅",
    "Effort today📅 Freedom tomorrow🕊️",
    "Good things take grind⏳",
    "Keep your grind private🤫",
    "Turn pressure💢 Into diamonds💎",
    "Growth hurts💢 But regret kills❌",
    "Fight weakness🥊 With willpower⚡",
    "Don’t count days📆 Make days count✅",
    "Success = Sweat + Sacrifice + Consistency🔁",
    "Storms end🌩️ But strength remains🛡️",
    "Be built different🧱",
    "Win quietly🤫 Celebrate loudly🎉",
    "Sacrifice comfort🛋️ For confidence💪",
    "Weakness leaves💨 When discipline enters🚪",
    "Fail cheap💸 Learn rich📚",
    "Consistency is the cheat code🎮",
    "Work like you’re broke💸",
    "Prove them wrong✅ Inspire yourself🔥",
    "Don’t chase likes👍 Chase goals🎯",
    "Success is rented💵 Rent is due daily📅",
    "Grind till your doubts disappear💭❌",
]   

projects_to_create = [
    "📖 MADLIBS",
    "🎯 NUMBER GUESSING GAME",
    "✊🖐️✌️ ROCK PAPER SCISSORS",
    "🧑🔞 AGE VERIFICATION SYSTEM",
    "🧮 SIMPLE CALCULATOR ➕ √",
    "⚖️ WEIGHT & 🌡️ TEMPERATURE CONVERTER",
    "💰 COMPOUND INTEREST CALCULATOR \n💱 CURRENCY CONVERTER",
    "🔢 IS NUMBER EVEN/ODD \n➕/➖ IS NUMBER POSITIVE/NEGATIVE",
    "⏳ COUNTDOWN TIMER",
    "🔢 NUMPAD \n#️⃣ GRID",
    "❓ QUIZ GAME",
    "🛒 SHOPPING CART PROGRAM",
    "🍿 CONCESSION STAND PROGRAM",
    "🎲 RANDOM NUMBERS",
    "🎲 DICE ROLLER PROGRAM",
    "⚙️ FUNCTIONS \n🔑 KEYWORD ARGUMENTS \n✨ *ARGS & **KWARGS \n🔁 ITERABLES \n🔍 MEMBERSHIP OPERATOR",
    "🔐 PASSWORD GENERATOR",
    "🔢 COUNT 1 TO A GIVEN NUMBER (3 methods)",
    "🔍 FIND FIRST OCCURRENCE",
    "📏 LENGTH FINDER",
    "➗ RANDOM MATH QUESTIONS",
    "😈📧 PRANK EMAIL BOMBER",
    "💵 PERSONAL EXPENSES TRACKER",
    "🥤 APP FOR ORDERING DRINKS","ODD NUM➖ \n EVEN NUM➕ \n NUM SQUARE✖️ USING LIST COMPREHENSION💯","MATCH CASE🧹","MODULES🌐"," SCOPE RESOLUTION 🔬","SECRET WORD GUESSING 🧐 "," BANKING PROGRAM 🏦 ","SLOR MACHINE 🎰 ","ENCRYPTION PROGRAM 🔒 🔐 "
]

workouts = [
    "Push-ups 💪",
    "Sit-ups 🏋️",
    "Pull-ups 🧗",
    "Squats 🦵",
    "Lunges 🏃",
    "Plank 🤸",
    "Burpees 🔥",
    "Mountain Climbers ⛰️",
    "Jumping Jacks 🤾",
    "High Knees 🦵",
    "Russian Twists 🌀",
    "Bicycle Crunch 🚴",
    "Tricep Dips 🪑",
    "Shoulder Taps 👊",
    "Calf Raises 🦶",
    "Glute Bridges 🍑",
    "Superman Stretch 🦸",
    "Side Plank ↔️",
    "Wall Sit 🧱",
    "Jump Squats 🦘"
]
def display_motivation():
    motivation = random.choice(phrases)
    print(f" {motivation}")
# Function
def display_subjects():
    subject = random.choice(list(subjects.keys()))
    topic =random.choice(subjects[subject])
    extra = random.choice(extras)
    motivation = random.choice(phrases)
    print(f" SUBJECT: {subject}")
    print()
    print(f" TOPIC: __{topic}__")
    print()
    print("     & some ")
    print()
    print(f" __{extra}__")    
    print("_______________________________")
    print(f" {motivation}")
def display_projects_to_create():
    create = random.choice(projects_to_create)
    motivation = random.choice(phrases)
    print(f" {create}")
    print()
    print(f" {motivation}")
def display_workouts():
    for x in range(10):
     workout =  random.choice(workouts)
     workout_rep = random.randint(num1, num2)
     print(f" {workout_rep} {workout}")
    
def expenses_tracker(runnings):
  
    expenses = []
    price = []
    description = []
    total = 0
  
    print("________MENU________")
    menu = {1:" ADD EXPENSES",
                 2:" VIEW ALL EXPENSES ",
                 3:" SHOW TOTAL SPENT",
                 4:" EXIT"}
    for  item,value in menu.items():
       print(f" {item}.{value}")
    try:
        a = int(input(" enter an option(1- 4)🎯: "))  
        if a == 1:
              b = input(" GOOD, now enter an expenses✍️: ")
              c = float(input(" enter the price💲: "))
              d = input(" enter a short description🗒️: ")
              
              if b == "":
                   print(" please add an expenses:✍️ ")
                   
                   b = input(" enter an expenses✍️: ") 
                   expenses.append(b)
              elif c == "":
                   print(" please enter a price💲: ")
                   c = float(input(" enter the price💲: "))
                   price.append(c)
              elif d == "":
                   print(" please enter a short description!📝")
                   d = input(" enter a short description🗒️: ")
                   description.append(d)
              else: 
              
                   print("🎉 expenses successfully added 🎉")   
                   print(" enter 2️⃣ to show expenses.")
                   expenses.append(b)
                   price.append(c)
                   description.append(d)
                   print()
        elif a == 2:
              if  len(expenses) < 1 or len(price) < 1 or len(description) <1:
                  print(" theres no expenses added yet ❌ ")
                  print(f" let's fix it by adding an expenses🛠️")
              else:
               print("_________________________________")   
               print(" heres all your  trash🗑️!")
               for expense in expenses:
                  print(f" expenses: {expense}", end ="")
               print()
               print(f" price :N{price}")
               for word in description:
                  print(f" description: {word}", end = "")
              print()
        elif a == 3:
              if len(price) < 1 :
                  print(" no price yet❌ ")
                  print(" try adding a price💲")
                  print("_________________________________")   
              else:
                  for item in price:
                      total += item
                  print(f" total: N{total:.2f}")    
        elif a == 4:
    # your text message here:
                 text = " GOODBYE😘"
    
                 import time
    
                 current_text = ""
    
                 print(end='   \x1b[?25l', flush=True)
    
                 while current_text != text:
                     for char in map(chr, range(32, 127)):
                         print(current_text + char)
                         time.sleep(0.001)
    
                         if char == text[len(current_text)]:
                             current_text += char
                             break
    
                     else:
                         current_text += text[len(current_text)]
                         print(current_text)
    
                 print('  \x1b[?25h')
                 running = False
                 
   
    except ValueError:
        print(" was expecting a number🔢")

    
    else:
         print(" please from below option (1-4) 👇")
         print(" OR ENTER 4 TO QUT🚪") 
what_to_do = [" TAKE AN ICE BATH🧊🚿"," CODE👨‍💻"," STUDY📚"," READ📖", " DOODLE✍️"," SOLVE MATH ☝️🤓"," TAKE A NAP💤😴"," WORKOUT🏋️"," MUSIC🎵", " DO A FLIP🤸"," TRY NO TIKTOK📵"," COMPLETE INCOMPLETE TASKS✅"]      
def display_what_to_do():
    do_this = random.choice(what_to_do)
    print(f" {do_this}")
def clear():
    for x in range(1, 100):
        print()
#welcome note 
welcome_message = ["WELCOME TO EVERYHING PERSONAL ABOUT ME🙈","TOO  LAZY TO DECIDE, I GAT U✊","TAKE A LOOK AT WHO'S HERE AGAIN😲","WHAT DO YOU WANT😊","THIS IS A MASSIVE PROJECT, HOW ABOUT YOU CHECK IT OUT","67","WHAT THE SIGMA DO U WANT🤷","WHATSUP EVERYBODY🙋","WELCOME TO OUR TRADE CENTER🏧"]    
our_menu = {1:" SUBJECT GENERATOR📚📖",
2:" RANDOM MOTIVATION💪" , 3: " PROJECT TO CREATE🛠️",4:" MATH QUESTIONS🔢",5:" WORKOUTS🏋️",6:" PERSONAL EXPENSES TRACKER✍️📉",7:"WHAT TO DO🙎",8:"EXIT🚪"}
def main():
    print(f" {random.choice(welcome_message)}")
    #display menu

    for item, value in our_menu.items():
        print(f" {item}.{value}")
    #user input
    user_input = input(" enter from above opion👆: ")
    running = True   
    #this handles the what will happen under certain user input
    while running:
        # display random subject generator
        if user_input == "1":
                
                if input(" press enter to continue") =="":
                    clear()
                    display_subjects()
                else:
                    break
    #display motivation
        elif user_input == "2":
                print("_______________________________")
                if input(" press enter to continue") == "":
                    clear()
                    display_motivation()
                else:
                   break
    #display python projects to make   )
        elif user_input == "3":
            print("_______________________________")
            if input(" press enter to continue") =="":
                clear()
                display_projects_to_create()
            else:
               break
        elif user_input == "4":
            #random math questions
           print(" WELCOME TO RANDOM MATH QUESTION GENETATOR🤓")
           while running:
            
            high = 100
            low = 1
            highs = 20
            
            sign = ("+", "-","/","*")
            num1 = random.randint(low, high)
            num2 = random.randint(low, high)
            op = random.choice(sign)
            answer = []
            guess = []
            if op == "+":
                answer.append(num1 + num2)
            elif op == "-":
              answer.append(max(num1,num2) - min(num1,num2))
            elif op == "*":
                answer.append(num1 * num2)
            elif op == "/" :
                answer.append(max(num1, num2) / min(num1, num2))
            g = input(f" {max(num1,num2)}{op}{min(num1,num2)}: (Q to quit): ")
            if g.lower() ==  "q":
                running = False
            else:
               try:
                g = float(g)
                guess.append(g)
                for item in answer:
                 item = int(item)
                 print(" you win!✅🎯" if                 answer==guess else " you loose❌")      
                 print(f" answer: {answer}")   
               except:
                 print(" was expecting a number🔢 ")
              
    #displays workout          
        elif user_input == "5":
            
             if input(" press enter to continue") =="":
                print("_______________________________")
                display_workouts()
        elif user_input == "6":
    #displays personal expenses tracker        
            print(" PERSONAL EXPENSES TRACKER🤓✍️")
            clear()
            running = False
            expenses_tracker(runnings = True)
        elif user_input == "7":
            print("_______________________________")
            if input(" press enter to continue") == "":
                    clear()
                    display_what_to_do()
            
        elif user_input == "8"     :
                 clear()
                 text = " GOODBYE😘"
    
                 import time
    
                 current_text = ""
    
                 print(end='   \x1b[?25l', flush=True)
    
                 while current_text != text:
                     for char in map(chr, range(32, 127)):
                         print(current_text + char)
                         time.sleep(0.001)
    
                         if char == text[len(current_text)]:
                             current_text += char
                             break
    
                     else:
                         current_text += text[len(current_text)]
                         print(current_text)
    
                 print('  \x1b[?25h')
                 break 
                 running = False
                 break
        else:
            print(" invalid input")
            break
if  __name__ == '__main__': 
 main()           
    #wow🤯😮 this is my biggest project yet    
        