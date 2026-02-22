from classes import *
import random
import time
from dijkstra2 import *
from affichage import *


def fusion_set(s, a, b) :
    """
    entrée :
    s : une liste de sets (chaque set contient des noeuds)
    deux noeuds a et b

    sortie : une liste de sets nouv_s, ainsi qu'un booléen qui indique si les deux sets dans lesquels sont contenus a et b sont fusionnés

    Le programme fusionne les sets dans lesquels sont contenus a et b uniquement si a et b sont dans des sets différents
    """
    ## les index finaux de a et b sont initlaisés ici
    ind_a = 0 ## ces deux index sont les index des sets dans lesquels se trouvent a et b (les sets sont dans une liste)
    ind_b = 0 
    for i in range(len(s)) :            
        if a in s[i] :
            ind_a = i
        if b in s[i] :
            ind_b = i

    if ind_a == ind_b : ## si a et b sont déjà dans le même set, on ne change pas la liste de sets
        return s, False
    else : # si a et b sont dans des sets différents 
        s.append(set(list(s[ind_a]) + list(s[ind_b]))) ## on crée un nouveau set qui est la fusion des sets de a et de b 

    nouv_s = list() ## on crée une nouvelle liste de sets avec le nouveau set fusionné et o  n'ajoute pas les anciens sets de a et de b 

    for i in range(len(s)) :
        if i != ind_a and i != ind_b :
            nouv_s.append(s[i])

    return nouv_s, True
            







def get_edges(g) :
    """ renvoie tous les arrêtes d'un grahe sous cette forme :
    [(0, 1), (5, 6) etc.]
    """

    ## cherchons ensuite toutes les arrêtes
    arretes = []

    for e in g.adj :
        for f in g.adj[e] :
            if not (e, f) in arretes :
                if not (f, e) in arretes :
                    arretes.append((e, f))

    return arretes





def create_map_labyrinthe(n, l) :
    """ génère un graphe D labyrinthe de taille n * n
    
    """
    res = GraphD() # non pondéré, en effet le kruskall aléatoire ne pioche pas les arrêtes di graphe par ordre croissant ou décroissant, mais de manière aléatoire


    ## on initialise les noeuds dans le graphe res
    for i in range(n * l) :
        res.ajouter_noeud(i)


    ## on initialise ensuite les arrêtes :

    for e in res.adj :
        ## la disjonction de cas suivante permet de vérifier qu'on n'ajoute pas une arrête qui déborde du graphe 
        
        if e % n != 0 :
            res.ajouter_arc(e, e - 1)

        if e % n != (n - 1) :
            res.ajouter_arc(e, e + 1)

        if e // n != 0 :
            res.ajouter_arc(e, e - n)

        if e // n != (l - 1) :
            res.ajouter_arc(e, e + n)

    return res
            


def randomized_kruskall(n, l, parcours) :
    """
    entrée : n, l les dimensions du graphe, parcours un booléen qui indique s'il faut afficher le labyrinthe en train de se constuire
    sortie : un graphe dictionnaire """

    ## initialisation du graphe labyrinthe

    g = create_map_labyrinthe(n, l)

    edges = get_edges(g)  ## on récupere les arrêtes avec get_edges() et on les stockes dans une liste edges. edges est ainsi de la forme [(0, 1), (5, 6) etc.]
    U = list()  ## notre liste qui va contenir les sets
    for e in g.adj : ## on initialise U avec autant de singletons que de noeuds du graphe 
        U.append({e})

    t = []

    random.shuffle(edges) ## on tire au hasard les arrêtes ## cette commande gère l'aléatoire dans l'algo kruskall. Shuffle une liste puis la parcourir non aléatoirement revient à la parcourir aléatoirement sans jamais tirer un élement de la liste deux fois
    cpt = 0 ## pour le pourcentage de génération du labyrinthe en mode affichage de la génération en temps réel

    while len(U) != 1 : ## tant que tous les noeuds ne sont pas dans le même set
        e = edges.pop() ## on prend aléatoirement une arrête de edges
        tmp = fusion_set(U, e[0], e[1]) ## ensuite, on fusionne les sets dans lesquels sont a et b (seulement si a et b sont dans des sets différents)
        U = tmp[0] ## on modifie alors U
        if tmp[1] : ## on gère le cas ou a et b ne sont pas dans le même set : si c'est le cas alors on garde l'arrête entre a et b pour le graphe final
            t.append(e)
            g_tmp = edgesToGraph(t)
            cpt += 1


            
        if parcours : ## on gère le cas ou on affiche le labyrinthe pendant qu'il est créé
            ## nous devons créer un nouveau graphe qui contient toutes les arrêtes sauf celles dans g_tmp  :
            ## on doit ajouter a g_tmp tous les noeuds restants en vide :
            gadj_tmp_pour_affichage = dict()
            for i in range(n*l) :
                gadj_tmp_pour_affichage[i] = set()
            for e in g_tmp.adj :
                gadj_tmp_pour_affichage[e] = g_tmp.adj[e]

            g_tmp_pour_affichage = GraphD()
            g_tmp_pour_affichage.adj = gadj_tmp_pour_affichage
            time.sleep(5/(n*l))
            print(afficher_laby4_sans_couleurs(g_tmp_pour_affichage, [[i + j * n for i in range(n)] for j in range(l)], {}), round((cpt/(n*l))*100), " %")
            

    return edgesToGraph(t)
        
                        
    
def edgesToGraph(l) :
    """ transforme une liste d'arrêtes en graphe dictionnaire non pondéré 
    entrée : l : une liste d'arrêtes de la forme [(1, 2), (3, 4) etc.]
    sortie : un graphe qui comprend les arrêtes de l"""
    res = GraphD()


    for e in l :
        if e[0] not in res.adj :
            res.ajouter_noeud(e[0])

        if e[1] not in res.adj :
            res.ajouter_noeud(e[1])


        res.ajouter_arc(e[0], e[1])
        res.ajouter_arc(e[1], e[0])

    return res




def gtopondere(g) :
    """ permet de transformer un graphe dictionnaire non pondéré en graphe pondéré (utilisé pour dijkstra car dijkstra tel qu'on l'a codé
    prend en paramètre un graphe pondéré... on aurait aussi pu modifier le dijkstra... """
    res = GraphD_p()
    for e in g.adj :
        res.adj[e] = set()
        for f in g.adj[e] :
            res.adj[e].add((f, 1))
    return res
    





def genereaffichelabyKruskall(n, l, couleur, solution, construction) :
    """ fonction qui permet de générer un labyrinthe avec la méthode de kruskall aléatoire
    entrée : les dimensions du graphe désiré n*l, et des booléens suivant si il faut afficher de la couleur, la solution,
    et construction pour afficher le labyrinthe en cours de construction """
    a = randomized_kruskall(n, l, construction)
    b = gtopondere(a)
    if solution : 
        c = dijkstra(b, 0, (n * l) - 1)[0]
    else :
        c = list() # une liste vide revient a ne pas afficher la solution
    if couleur : 
        afficher_laby4(a, [[i + j * n for i in range(n)] for j in range(l)], c)

    else :
        d = afficher_laby4_sans_couleurs(a, [[i + j * n for i in range(n)] for j in range(l)], c)
        print(d)   


## test
##genereaffichelabyKruskall(20, 20, False, True, True)
