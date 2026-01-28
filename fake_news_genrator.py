import random
subjects = [
    "Local man", "Local woman", "Government officials", "Scientists", "Researchers",
    "Famous YouTuber", "Social media influencer", "Tech CEO", "Startup founder",
    "School principal", "College student", "Engineering student", "AI robot",
    "Chatbot", "Delivery boy", "Auto driver", "Street vendor", "Shopkeeper",
    "Police officer", "Traffic constable", "Doctor", "Nurse", "Fitness trainer",
    "Gym owner", "Food blogger", "Travel vlogger", "News reporter", "TV anchor",
    "Movie actor", "Film director", "Music producer", "Rapper", "Singer",
    "Cricket fan", "Football coach", "Referee", "Gamer", "Esports player",
    "Hacker", "Cyber expert", "Ethical hacker", "Data scientist",
    "Software engineer", "App developer", "Web designer", "Cloud engineer",
    "College professor", "Tuition teacher", "Pet dog", "Pet cat"
]

actions = [
    "accidentally invented", "secretly launched", "officially announced",
    "was caught testing", "claimed to discover", "denied responsibility for",
    "went viral after using", "shocked everyone by building",
    "leaked plans about", "confirmed rumors of", "postponed the launch of",
    "canceled the release of", "mistakenly approved", "urgently recalled",
    "silently upgraded", "loudly protested against",
    "celebrated after creating", "apologized for breaking",
    "blamed AI for creating", "blamed interns for deleting",
    "tested during lunch break", "experimented with at midnight",
    "livestreamed while using", "tweeted about discovering",
    "uploaded a vlog explaining", "accidentally deleted",
    "recovered after crashing", "revealed secrets about",
    "announced a partnership involving", "refused to comment on",
    "panic-bought", "invested heavily in", "banned the usage of",
    "praised the success of", "mocked the failure of",
    "leaked screenshots showing", "tested secretly",
    "bragged online about", "complained publicly about",
    "celebrated the shutdown of", "delayed due to bugs in",
    "rushed the deployment of", "questioned the safety of",
    "rewrote the code for", "outsourced the work on",
    "forgot the password to", "lost access to",
    "patched vulnerabilities in", "retired after building"
]

objects = [
    "time machine", "flying bicycle", "invisible phone", "unlimited free Wi-Fi",
    "talking fridge", "self-cooking food", "mind-reading helmet",
    "teleportation app", "AI-powered slippers", "smart samosa",
    "robot teacher", "automatic exam passer", "self-driving chair",
    "hologram projector", "emotion-detecting camera",
    "voice-controlled door", "passwordless login system",
    "bug-free software", "infinite battery", "solar-powered laptop",
    "transparent laptop", "smart water bottle", "AI alarm clock",
    "virtual girlfriend simulator", "virtual reality classroom",
    "digital currency", "quantum computer", "chatbot assistant",
    "facial recognition mirror", "auto-writing pen",
    "wireless charging road", "smart traffic signal",
    "language translation earbuds", "AI resume screener",
    "automatic code generator", "deepfake detector",
    "metaverse office", "online exam hacker",
    "cloud storage leak", "social media algorithm",
    "recommendation engine", "voice cloning software",
    "image generation model", "fake news generator",
    "satellite internet", "drone delivery system",
    "smart farming robot", "AI health scanner",
    "emotion tracking app", "virtual time travel simulation"
]

random_subject = int(random.randint(0,len(subjects)-1))
random_actions = int(random.randint(0,len(actions)-1))
random_objects = int(random.randint(0,len(objects)-1))

news  =  f"{subjects[random_subject]} {actions[random_actions]} {objects[random_objects]}"


print("News: ",news)

