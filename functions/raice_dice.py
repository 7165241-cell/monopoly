import random
def dice():
    rice = []
    for i in range(2):
        for i in range(1,7):
            rice.append(i)
    random.shuffle(rice)
    return rice[:2]
