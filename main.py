import random 

match_num = 10
rounds = 100
points = {("c", "c"): (3,3), ("c", "d"): (0,5), ("d", "c"): (5,0), ("d", "d"): (0,0)}

# Basic strategy models
def tit_for_tat(m, y):
    return y[-1] if y else "c"

def always_cooperate(m, y):
    return "c"

def always_defect(m, y):
    return "d"

def random_jester(m, y):
    return random.choice(["c", "d"])

models = {
    "tit for tat": tit_for_tat,
    "random": random_jester,
    "always cooperate": always_cooperate,
    "always defect": always_defect
}


# Game mechanics
def match(model1, model2, repeat=rounds):
    hist1 = []
    hist2 = []
    score1 = score2 = 0
    for i in range(repeat):
        move1 = model1(hist1, hist2)
        move2 = model2(hist2, hist1)
        p1, p2 = points[(move1, move2)]
        score1 += p1
        score2 += p2
        hist1.append(move1)
        hist2.append(move2)
    return score1, score2

#Calculates win percentages for every model
def tournament_wins(matches=match_num):
    names = list(models)
    wins = {name: 0 for name in names}
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            a, b = names[i], names[j]
            for k in range(matches):
                score1, score2 = match(models[a], models[b])
                if score1 > score2:
                    wins[a]+=1
                elif score2 > score1:
                    wins[b]+=1
    matches_played = (len(names)-1) * matches
    for name in names:
        win_per = wins[name] / matches_played * 100
        print(name, "|", round(win_per), "%")

# Calculates average scores and score percentages
def tournament_scores(matches=match_num):
    names = list(models)
    points = {name: 0 for name in names}
    rounds_played = {name: 0 for name in names}

    for i in range(len(names)):
        for j in range(i, len(names)):
            a, b = names[i], names[j]
            for k in range(matches):
                score1, score2 = match(models[a], models[b])
                points[a] += score1
                points[b] += score2
                rounds_played[a] += rounds
                rounds_played[b] += rounds
    for name in names:
        avg = points[name] / rounds_played[name]
        print(name, "|", round(avg / 5 *100), "%")

tournament_scores()
# tournament_wins()