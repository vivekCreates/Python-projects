import random

subjects = ["Sharukh Khan","Virat Kohli"]
actions = ["rides of buffalo","plays a cricket"]
objects = ["at the India Gate","with football"]

random_subject = int(random.randint(0,len(subjects)-1))
random_actions = int(random.randint(0,len(actions)-1))
random_objects = int(random.randint(0,len(objects)-1))

news  =  f"{subjects[random_subject]} {actions[random_actions]} {objects[random_objects]}"


print("News: ",news)

