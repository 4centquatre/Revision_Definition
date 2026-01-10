import streamlit as st
from random import randint

dico = {
    0: ["Absorption", "Processus permettant le passage des nutriments de la lumière intestinale vers le sang ou la lymphe"],
    1: ["Accident vasculaire cérébral", "Toute ischémie ou hémorragie au niveau d'un vaisseau cérébral"],
    2: ["Acidose", "Augmentation du pH sanguin"],
    3: ["Allergie", "Réaction exagérée du système immunitaire à une substance étrangère"],
    4: ["Anatomie", "Science qui étudie la forme et les relations entre les organes"],
    5: ["Anémie", "Diminution de la concentration sanguine d'hémoglobine"],
    6: ["Anévrisme", "Dilatation de la paroi d'une artère"],
    7: ["Angiographie", "Examen radiographique des vaisseaux sanguins à l'aide d'un produit de contraste"],
    8: ["Angioplastie", "Intervention chirurgicale visant à réparer ou dilater un vaisseau sanguin"],
    9: ["Anoxémie", "Absence d'oxygène dans le sang"],
    10: ["Anoxie", "Absence d'oxygène au niveau d'un tissu ou d'un organe"],
    11: ["Anorexie", "Perte de l'appétit"],
    12: ["Apnée", "Arrêt temporaire de la respiration"],
    13: ["Appareil", "Ensemble d'organes assurant une fonction commune"],
    14: ["Artérite", "Inflammation des artères"],
    15: ["Articulation", "Point de jonction entre deux os"],
    16: ["Arythmie", "Trouble du rythme cardiaque"],
    17: ["Asthénie", "Affaiblissement de l'état général"],
    18: ["Athérome", "Dépôt lipidique dans la paroi des artères"],
    19: ["Athérosclérose", "Durcissement de la paroi des artères associé à un dépôt lipidique"],
    20: ["Atrophie", "Diminution du volume d'un tissu ou d'un organe"],
    21: ["Automatisme cardiaque", "Capacité du cœur à se contracter sans innervation nerveuse"],
    22: ["Axone", "Prolongement unique du neurone transmettant l'influx nerveux"],

    23: ["Biomolécule", "Molécule présente chez les êtres vivants"],
    24: ["Biopsie", "Prélèvement d'un fragment de tissu pour analyse"],
    25: ["Bradycardie", "Ralentissement du rythme cardiaque"],
    26: ["Bronchiolite", "Inflammation des bronchioles"],
    27: ["Bronchite", "Inflammation des bronches"],
    28: ["Bronchorrhée", "Augmentation de l'écoulement du mucus bronchique"],

    29: ["Cachexie", "Amaigrissement extrême et affaiblissement général"],
    30: ["Cardiomyopathie", "Affection du muscle cardiaque"],
    31: ["Carence", "Manque d'un ou plusieurs nutriments essentiels"],
    32: ["Cellule", "Unité structurale et fonctionnelle de l'organisme"],
    33: ["Céphalée", "Douleur localisée au niveau de la tête"],
    34: ["Cerveau", "Organe du système nerveux central"],
    35: ["Cyanose", "Coloration bleutée de la peau"],

    36: ["Déglutition", "Action d'avaler"],
    37: ["Déshydratation", "Diminution de la quantité d'eau dans l'organisme"],
    38: ["Diarrhée", "Émission de selles liquides"],
    39: ["Diastole", "Phase de relâchement du cœur"],
    40: ["Digestion", "Transformation des aliments en nutriments"],
    41: ["Dyspnée", "Difficulté respiratoire"],

    42: ["ECG", "Enregistrement de l'activité électrique du cœur"],
    43: ["Embolie", "Obstruction brutale d'un vaisseau par un caillot"],
    44: ["Encéphale", "Partie du système nerveux contenue dans le crâne"],
    45: ["Enzyme", "Protéine accélérant une réaction chimique"],
    46: ["Épithélium", "Tissu constitué de cellules jointives"],
    47: ["Expectoration", "Rejet de sécrétions par les voies respiratoires"],

    48: ["Fibrose", "Formation excessive de tissu fibreux"],
    49: ["Fréquence cardiaque", "Nombre de battements du cœur par minute"],

    50: ["Glycémie", "Concentration de glucose dans le sang"],
    51: ["Glande", "Organe produisant une substance"],
    52: ["Glucose", "Sucre simple utilisé comme source d'énergie"],

    53: ["Hématose", "Échanges gazeux entre l'air et le sang"],
    54: ["Hémorragie", "Écoulement de sang hors des vaisseaux"],
    55: ["Hypertension", "Augmentation de la pression artérielle"],
    56: ["Hypoxie", "Diminution de l'apport en oxygène aux tissus"],

    57: ["Inflammation", "Réaction de défense de l'organisme"],
    58: ["Insuline", "Hormone hypoglycémiante produite par le pancréas"],
    59: ["Ischémie", "Diminution de l'apport sanguin à un tissu"],

    60: ["Lipide", "Molécule organique hydrophobe"],
    61: ["Lymphe", "Liquide circulant dans les vaisseaux lymphatiques"],

    62: ["Métabolisme", "Ensemble des réactions chimiques de l'organisme"],
    63: ["Mitochondrie", "Organite produisant l'énergie cellulaire"],

    64: ["Nécrose", "Mort d'un tissu"],
    65: ["Neurone", "Cellule nerveuse spécialisée"],

    66: ["Œdème", "Accumulation de liquide dans un tissu"],
    67: ["Organe", "Ensemble de tissus assurant une fonction"],

    68: ["Pathologie", "Étude des maladies"],
    69: ["Phagocytose", "Destruction d'éléments étrangers par une cellule"],
    70: ["Pouls", "Perception des battements artériels"],

    71: ["Respiration", "Ensemble des échanges gazeux"],
    72: ["Rythme cardiaque", "Succession des contractions du cœur"],

    73: ["Système", "Ensemble d'organes ayant une fonction commune"],
    74: ["Systole", "Phase de contraction du cœur"],

    75: ["Thrombose", "Formation d'un caillot dans un vaisseau"],
    76: ["Tissu", "Ensemble de cellules spécialisées"],

    77: ["Ultrastructure", "Organisation fine des éléments cellulaires"],
    78: ["Vaisseau", "Conduit transportant le sang ou la lymphe"],
    79: ["Ventilation", "Renouvellement de l'air dans les poumons"]
}


if "score" not in st.session_state:
    st.session_state.score = 0
if "questions" not in st.session_state:
    st.session_state.questions = {}
if "dico_reponses" not in st.session_state:
    st.session_state.dico_reponses = {}
if "current" not in st.session_state:
    st.session_state.current = None
if "step" not in st.session_state:
    st.session_state.step = "question"
if "end" not in st.session_state:
    st.session_state.end = {}
if "dico" not in st.session_state:
    st.session_state.dico = dico.copy()
if "indice" not in st.session_state:
    st.session_state.current = None
if "indice2" not in st.session_state:
    st.session_state.current = None

st.title("Quiz Définitions")

if st.session_state.step == "question":
    st.session_state.reponse = ""
    if len(st.session_state.questions.keys()) >= len(st.session_state.dico.keys()):
        st.session_state.step = "fin"
        st.rerun()
    tab_indices = []
    for cle in st.session_state.dico.keys():
        tab_indices.append(cle)
    i = randint(0, len(tab_indices) - 1)
    while tab_indices[i] in st.session_state.questions.keys():
        i = randint(0, len(tab_indices) - 1)
    indice = tab_indices[i]
    st.session_state.indice = indice
    st.session_state.step = "reponse"
    st.rerun()

if st.session_state.step == "reponse":
    indice2 = randint(0,len(st.session_state.dico[st.session_state.indice])-1)
    st.session_state.indice2 = indice2
    question = st.session_state.dico[st.session_state.indice][st.session_state.indice2]
    st.session_state.questions[st.session_state.indice] = question
    st.write("Question : "+question)
    with st.form("form_reponse"):
        reponse = st.text_input("Écris ta réponse", key="reponse_input")
        validee = st.form_submit_button("Valider")

    if st.button("Stop"):
        st.session_state.step = "fin"
        st.rerun()

    elif validee:
        st.session_state.step = "feedback"
        st.session_state.reponse = reponse
        st.session_state.dico_reponses[st.session_state.indice] = reponse   
        st.rerun()

if st.session_state.step == "feedback":
    chaine = ""
    for car in st.session_state.dico[st.session_state.indice]:
        chaine += car + " "
    st.write("La réponse était : "+chaine)
    st.write("Ta réponse était : "+st.session_state.reponse)
    vrai_faux = st.radio("Tu as eu :", ["Vrai", "Faux"], horizontal=True)

    if st.button("Continuer"):
        if vrai_faux == "Vrai":
            st.session_state.score += 1
        elif vrai_faux == "Faux":
            st.session_state.end[st.session_state.indice] = st.session_state.dico[st.session_state.indice]
        st.session_state.step = "question"
        st.rerun()

if st.session_state.step == "fin":
    st.write("C'est fini ! Ton score est de : "+str(st.session_state.score)+"/"+str(len(st.session_state.dico_reponses.keys()))+ " Bravo mon coeur t'es trop forte !")
    if len(st.session_state.end.keys())>1:
        st.write("Tes reponses fausses etaient : ")
    elif len(st.session_state.end.keys()) == 1:
        st.write("Ta reponse fausse etait : ")
    else:
        st.write("Tu n'as eu aucune reponse fausse bravo !")
    for tab in st.session_state.end.values():
        chaine = ""
        for item in tab:
            chaine = chaine + str(item) + " "
        st.write(chaine)
    if st.button("Refaire"):
        st.session_state.score = 0
        st.session_state.questions = {}
        st.session_state.end = {}
        st.session_state.current = None
        st.session_state.step = "question"
        st.session_state.dico = dico.copy()
        st.session_state.indice = None
        st.session_state.indice2 = None
        st.session_state.reponse = ""
        st.session_state.dico_reponses = {}
        st.rerun()
    elif st.button("Refaire avec tes erreurs"):
        if len(st.session_state.end) > 0:
            st.session_state.questions = {}
            st.session_state.score = 0
            st.session_state.current = None
            st.session_state.step = "question"
            st.session_state.dico = st.session_state.end.copy()
            st.session_state.end = {}
            st.session_state.indice = None
            st.session_state.indice2 = None
            st.session_state.reponse = ""
            st.session_state.dico_reponses = {}
            st.rerun()
        else:
            st.warning("Tu n'as aucune erreur à refaire.")


