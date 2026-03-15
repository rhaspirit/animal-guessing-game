import streamlit as st
import random

ANIMALS = [
    "red panda", "panda", "bunny", "rabbit", "dog", "cat", "horse", "monkey",
    "fox", "chicken", "pig", "cow", "penguin", "elephant", "tiger", "lion",
    "giraffe", "zebra", "bear", "polar bear", "wolf", "dolphin", "whale",
    "shark", "eagle", "owl", "parrot", "duck", "goose", "frog", "turtle",
    "snake", "crocodile", "gorilla", "cheetah", "leopard", "hippo", "rhino",
    "kangaroo", "koala", "deer", "moose", "camel", "donkey", "sheep", "goat",
    "hamster", "squirrel", "beaver", "otter", "seal", "walrus", "flamingo",
    "peacock", "toucan", "bat", "hedgehog", "raccoon", "skunk", "sloth"
]

HINTS = {
    "red panda": ["I am native to the eastern Himalayas", "I have a bushy ringed tail", "Despite my name I am not closely related to the giant panda"],
    "panda": ["I am black and white", "I eat bamboo almost exclusively", "I am native to China"],
    "bunny": ["I have long ears", "I love to hop around", "I am often kept as a pet"],
    "rabbit": ["I have long ears", "I live in burrows underground", "I am known for reproducing quickly"],
    "dog": ["I am known as mans best friend", "I bark to communicate", "I am the most popular pet in the world"],
    "cat": ["I purr when I am happy", "I am known for being independent", "I meow to communicate with humans"],
    "horse": ["I am used for riding", "I sleep standing up", "I communicate by neighing"],
    "monkey": ["I love to climb trees", "I am known for eating bananas", "I am a primate"],
    "fox": ["I am known for being clever", "I have a big bushy tail", "I make a screaming sound"],
    "chicken": ["I am a common farm animal", "I lay eggs", "I cluck and crow"],
    "pig": ["I am known for rolling in mud", "I oink to communicate", "I am considered very intelligent"],
    "cow": ["I am kept on farms for milk", "I moo to communicate", "I have four stomachs"],
    "penguin": ["I am a bird but cannot fly", "I live in cold climates", "I waddle when I walk"],
    "elephant": ["I am the largest land animal", "I have a long trunk", "I never forget"],
    "tiger": ["I am the largest wild cat", "I have orange and black stripes", "I am a solitary hunter"],
    "lion": ["I am known as the king of the jungle", "I live in groups called prides", "The males have a large mane"],
    "giraffe": ["I am the tallest animal on earth", "I have a very long neck", "I have spotted patterns on my body"],
    "zebra": ["I look like a horse with stripes", "No two of me have the same pattern", "I live in Africa"],
    "bear": ["I hibernate in winter", "I love to eat honey", "I am one of the largest land predators"],
    "polar bear": ["I live in the Arctic", "My fur appears white", "I am an excellent swimmer"],
    "wolf": ["I live and hunt in packs", "I howl at the moon", "I am the ancestor of domestic dogs"],
    "dolphin": ["I am considered one of the smartest animals", "I use echolocation to navigate", "I love to leap out of the water"],
    "whale": ["I am the largest animal on earth", "I breathe air despite living in the ocean", "I communicate through songs"],
    "shark": ["I am a fish with multiple rows of teeth", "I can smell blood from miles away", "I have to keep moving to breathe"],
    "eagle": ["I am a symbol of freedom", "I have incredibly sharp eyesight", "I build my nest at the top of tall trees"],
    "owl": ["I can rotate my head almost all the way around", "I am known for being wise", "I am mostly active at night"],
    "parrot": ["I can mimic human speech", "I am known for my colorful feathers", "I am often kept as a pet"],
    "duck": ["I quack to communicate", "I love to swim", "I have waterproof feathers"],
    "goose": ["I am known for being aggressive", "I fly in a V formation", "I honk loudly"],
    "frog": ["I start my life as a tadpole", "I can jump very high relative to my size", "I croak to communicate"],
    "turtle": ["I carry my home on my back", "I am one of the oldest reptiles on earth", "I can live for over 100 years"],
    "snake": ["I have no legs", "I shed my skin as I grow", "I flick my tongue to smell the air"],
    "crocodile": ["I am one of the oldest reptiles on earth", "I have the strongest bite of any animal", "I can hold my breath underwater for over an hour"],
    "gorilla": ["I am the largest primate", "I walk on my knuckles", "I share 98% of my DNA with humans"],
    "cheetah": ["I am the fastest land animal", "I have black tear-like streaks on my face", "I can go from 0 to 60mph in seconds"],
    "leopard": ["I am known for dragging prey up into trees", "I have rosette shaped spots", "I am a solitary big cat"],
    "hippo": ["I spend most of my day in water", "I am one of the most dangerous animals in Africa", "Despite my size I can run very fast"],
    "rhino": ["I have one or two horns on my nose", "I have very thick skin", "I am one of the largest land animals"],
    "kangaroo": ["I carry my young in a pouch", "I can only move both back legs together", "I am native to Australia"],
    "koala": ["I sleep up to 22 hours a day", "I eat eucalyptus leaves", "I am native to Australia"],
    "deer": ["I shed and regrow my antlers every year", "I am known for being very fast and graceful", "I freeze in headlights"],
    "moose": ["I am the largest member of the deer family", "I have very large flat antlers", "I love to wade in lakes and rivers"],
    "camel": ["I store fat in my hump", "I can go weeks without water", "I am used for transport in deserts"],
    "donkey": ["I am known for being stubborn", "I bray to communicate", "I have been used to carry heavy loads for centuries"],
    "sheep": ["I am kept on farms for wool", "I live in flocks", "I bleat to communicate"],
    "goat": ["I will eat almost anything", "I am an excellent climber", "I have rectangular pupils"],
    "hamster": ["I store food in my cheek pouches", "I love to run on wheels", "I am a popular small pet"],
    "squirrel": ["I bury nuts to eat later", "I have a big bushy tail", "I am an excellent climber"],
    "beaver": ["I build dams in rivers", "I have large flat tail", "I have very strong teeth for chewing wood"],
    "otter": ["I hold hands with others while sleeping so I don't drift away", "I love to slide on riverbanks", "I use rocks to crack open shellfish"],
    "seal": ["I am known for balancing balls on my nose", "I live both on land and in the sea", "I have flippers instead of legs"],
    "walrus": ["I have large tusks", "I have very thick wrinkled skin", "I love to lounge on Arctic ice"],
    "flamingo": ["I stand on one leg", "I get my pink color from my diet", "I live in large flocks"],
    "peacock": ["I am known for my spectacular tail feathers", "Only the males have colorful feathers", "I can fan my tail into a giant display"],
    "toucan": ["I have an enormous colorful beak", "I am native to the rainforest", "My beak is actually very light despite its size"],
    "bat": ["I am the only mammal that can truly fly", "I use echolocation to navigate at night", "I sleep hanging upside down"],
    "hedgehog": ["I am covered in spines", "I roll into a ball when scared", "I love to eat insects and worms"],
    "raccoon": ["I am known for washing my food before eating", "I have a distinctive black mask around my eyes", "I am very good with my front paws"],
    "skunk": ["I spray a foul smelling liquid when threatened", "I have a distinctive black and white pattern", "Most predators avoid me"],
    "sloth": ["I am the slowest mammal on earth", "I spend most of my life hanging upside down in trees", "It takes me a month to digest a single meal"],
}

if "started" not in st.session_state:
    st.session_state.started = False
if "animal" not in st.session_state:
    st.session_state.animal = None
if "guesses_left" not in st.session_state:
    st.session_state.guesses_left = 10
if "history" not in st.session_state:
    st.session_state.history = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "won" not in st.session_state:
    st.session_state.won = False
if "hint_index" not in st.session_state:
    st.session_state.hint_index = 0

st.title("Animal Guessing Game")

def start_game():
    st.session_state.started = True
    st.session_state.animal = random.choice(ANIMALS)
    st.session_state.guesses_left = 10
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.hint_index = 0

if not st.session_state.started:
    st.write("Welcome! Think you can guess the animal I'm thinking of?")
    if st.button("Start Game"):
        start_game()
        st.rerun()

else:
    st.write("I'm thinking of an animal — you have 10 guesses!")

    if st.session_state.history:
        st.subheader("Your guesses so far:")
        for i, (guess, result) in enumerate(st.session_state.history, 1):
            st.write(f"**{i}.** {guess} → {result}")

    if st.session_state.game_over:
        if st.session_state.won:
            st.success(f"YOU WON! The animal was **{st.session_state.animal}**!")
        else:
            st.error(f"Out of guesses! The animal was **{st.session_state.animal}**.")
        if st.button("Play Again"):
            start_game()
            st.rerun()

    else:
        if st.session_state.guesses_left == 1:
            st.warning("This is your FINAL guess, make it count!")
        else:
            st.write(f"**Guesses remaining: {st.session_state.guesses_left}**")

        # hint button
        hints = HINTS.get(st.session_state.animal, [])
        if st.session_state.hint_index < len(hints):
            if st.button(f"Get Hint (costs 1 guess)"):
                hint = hints[st.session_state.hint_index]
                st.session_state.hint_index += 1
                st.session_state.guesses_left -= 1
                st.session_state.history.append(("💡 Hint", hint))
                if st.session_state.guesses_left == 0:
                    st.session_state.game_over = True
                st.rerun()
        else:
            st.write("No more hints available!")

        with st.form("guess_form", clear_on_submit=True):
            guess = st.text_input("Enter your guess:")
            submitted = st.form_submit_button("Submit")

        if submitted and guess:
            if guess.lower() == st.session_state.animal:
                st.session_state.history.append((guess, "Correct!"))
                st.session_state.won = True
                st.session_state.game_over = True
            else:
                st.session_state.guesses_left -= 1
                st.session_state.history.append((guess, "Wrong!"))
                if st.session_state.guesses_left == 0:
                    st.session_state.game_over = True
            st.rerun()