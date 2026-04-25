def classify(score):
    if score <= 20: return 'Conservador'
    if score <= 40: return 'Moderado'
    return 'Arrojado'