""" tout s'execute ici """
from randomized_kruskall import *
from randomized_DFS import *
from classes import *


Continuer = True


print("Bienvenue dans le projet labyrinthe. Il y a deux façons de générer un labyrinthe : avec la méthode proposée dans le projet (sorte de DFS aléatoire), soit avec un kruskall aléatoire.")

while Continuer :
    

    

    typeLaby = input("Voulez vous générer un labyrinthe avec la méthode du DFS aléatoire ou la méthode du kruskall aléatoire ? Entrez \"Kruskall\" ou \"DFS\" ? ")
    lignes = 0
    colonnes = 0
    while lignes == 0 or colonnes == 0 : 
        colonnes = abs(int(input("Entrez le nombre de colonnes du labyrinthe : "))) ## pour contrer les utilisateurs qui voudraient générer un labyrinthe de dimension négative ! 
        lignes = abs(int(input("Entrez le nombre de lignes du labyrinthe : ")))
        if lignes == 0 or colonnes == 0 :
            print("Un labyrinthe qui n'existe pas n'est pas un labyrinthe ! impossible de générer un graphe de largeur ou de longueur 0 ! ")
    solution = input("Voulez vous générer un labyrinthe avec la solution ou non ?  Entrez \"Oui\" ou \"Non\" : ")
    parcours = input("Voulez vous afficher le labyrinthe en train de se construire (L'animation est plus longue dans IDLE que dans le terminal) ? Entrez \"Oui\" ou \"Non\"")
    if solution == "Oui" :
        couleur = input("Voulez vous mettre de la couleur dans le graphe pour mieux voir la solution ? Si oui, cela implique d'executer le code dans le terminal après avoir installé la librairie colorama. Entrez \"Oui\" ou \"Non\" : ")
    else :
        couleur = "Non"
    



    if solution == "Oui" :
        solution = True
    if solution == "Non" :
        solution = False

    if couleur == "Oui" :
        couleur = True

    if couleur == "Non" :
        couleur = False
    if parcours == "Oui" :
        parcours = True
    if parcours == "Non" :
        parcours = False

    

    if typeLaby == "Kruskall" :
        
        genereaffichelabyKruskall(colonnes, lignes, couleur, solution, parcours)

    if typeLaby == "DFS" :
        genereaffichelabyDFS(colonnes, lignes, couleur, solution, parcours)



    cont = str(input("Voulez vous générer un autre labyrinthe ? Oui / Non : "))
    if cont == "Non" :
        Continuer = False
    if cont == "Oui" :
        Continuer = True

print("Merci !")

    
        

