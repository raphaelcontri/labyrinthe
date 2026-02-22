from dijkstra2 import *
from classes import *
import random
import time
from affichage import *


def parcours_labyrinthe(n, l, construction) :
    """ crée un labyrinthe de taille n * n
    entrée : les dimensions n et l du labyrinthe désiré, construction est un booléen qui indique s'il faut afficher le labyrinthe en construction ou non
    sortie : un objet graphe qui correspond au labyrinthe

    """

    matrice = [[i + j * n for i in range(n)] for j in range(l)]


    # on commence a la case (0, 0)

    g = GraphM(n * l) # on crée un graphe matrice avec n * n noeuds

    pile = list()
    pile.append(0) # on ajoute les coordonnées du début du parcours du graphe
    vus = set()
    s = random.randint(0, n * l)
    t = 0

    ## fonctionnement de l'algorithme : il s'apparente à un DFS itératif,
    ## on part de n'importe quel noeud s du labyrinthe / grpahe.
    ## ensuite, on rentre dans la boucle while :
    ## pn regarde les voisins encore non visités autour du noeud s
    ## on prend un noeud au hasard s2 parmi les voisins encore non visités
    ## on l'ajoute en haut de la pile car au prochain passage dans la boucle, on considérera s2
    ## on crée un aec entre s et s2
    ## si s n'avait pas de voisins non visités, alors on était dans le cas d'un cul de sac, et on remonte dans la pile(comme si on effectuait un chemin en sans inverse dans le labyrinthe en construction)


    while len(pile) != 0 :


        voisinnage = voisinsnonvisites(matrice, vus, s)
        
        random.shuffle(voisinnage) #uniquement là qu'on gère le caractère aléatoire du labyrinthe. Sans cette ligne tous les labyrinthes seraient égaux
        ## on aurait probablement pu juste tirer un élement au hasard dans voisinnage
        
   
        if len(voisinnage) > 0 : ## si tous les voisins de s n'ont pas encore été visités : 
            t += 1
            s2 = voisinnage[0] ## on visite un voisin qui est le premier dans la liste des voisins libres de s
            pile.append(s2)
            vus.add(s2)
            g.adj[s][s2] = True ## on ajoute l'arête entre s et le voisin qu'on visite (dans les deux sens car le graphe est non orienté)
            g.adj[s2][s] = True
            s = s2 # le voisin qu"on vient de visiter devient le prochain voisin considéré 

        else : #si tous les voisins de s ont déja été visités, alors on le pope de la pile. Ca forme un cul de sac dans un labyrinthe, par exemple. 
            s = pile.pop() ## on orend alors un nouveau sommet encore non considéré
        if construction :
            print(afficher_laby4_sans_couleurs(g, matrice, {}, s), round((t/(n*l))*100), " % ")
            time.sleep(5/(n * l))
            

            

    return g

        
        
            



def voisinsnonvisites(matrice, vus, s) :
    """ renvoie les voisins encore non visités d'un noeud du graphe, en prenant en compte la matrice du labyrinthe et le set vus
    Rq : les valeurs de la matrice du labyrinthe n'ont pas d'intérêts et servent seulement à effectuer des calculs spour éviter les effets de bords, etc. Nous aurions pu largement nous passer de ce paramètre et le remplacer par les dimensions du labyrinthe
    entrée : une matrice de la taille du labyrinthe (qui ne sert qu'a faire des calculs relatif aux dimensions de la matrice), un set vus, et un sommet s
    sortie : une liste des voisins encore non visités de la matrice """

    # s est un entier
    
    res = list() # liste qui contiendra temporairement tous les voisins de s

    ## formules pour trouver les coordonnées de s dans la matrice du labyrinthe (formules troucées par tatonnement)
    ligne = s // len(matrice[0]) ## ligne
    colonne = s % len(matrice[0]) ## colonne

    ## on fait une disjonction de cas en évitant les effets de bords. 

    if ligne < len(matrice) - 1 :
        if not s + len(matrice[0]) in vus :
            res.append(s + len(matrice[0]))

    if ligne > 0 :
        if not s - len(matrice[0]) in vus :
            res.append(s - len(matrice[0]))

    if colonne > 0 :
        if not s - 1 in vus :
            res.append(s - 1)

    if colonne < len(matrice[0]) - 1 :
        if not s + 1 in vus :
            res.append(s + 1)

    return res
                       


def matrice(n, l) :
    """ petite fonction piur créer une matrice de dimension n * l, utile poiur les calculs """
    return [[i + j * n for i in range(n)] for j in range(l)]     
    
   
def gtopondere(g) :
    """ transforme un graphe en graphe pondéré avec 1 pour le poids ou inf si innaccessible
    est utilisé pour l'algorithme de djikstra.
    entrée : un graphe g non pondéré
    sortie : un graphe g pondéré """
    res = []
    for e in g.adj :
        tmp = []
        for f in e :
            if f is True :
                tmp.append(1)
            else :
                tmp.append(float('inf'))
        res.append(tmp)

    res2 = GraphM_p(len(g.adj))
    res2.adj = res
    return res2






def genereaffichelabyDFS(n, l, couleur, solution, parcours) :
    """ entrée : les dimensiosn du labyrinthe, un booléen pour si le labyrinthe est coloré ou non, et un autre pour si la solution est affichée ou non
    parcours est un booléen qui indique si le labyrinthe doit s'afficher en train de se construire
    Rq : si la solution n'est pas affichée, alors le labyrinthe n'est pas coloré,
    Si la solution n'est pas affichée, alors on le considère comme un labyrinthe dont la solution est à afficher mais avec 0 noeuds du chemin a afficher"""
    a = parcours_labyrinthe(n, l, parcours)
    b = gtopondere(a)
    if solution : 
        c = dijkstra(b, 0, (n * l) - 1)[0]
    else :
        c = list() # une liste vide revient a ne pas afficher la solution
    if not couleur : 
        d = afficher_laby4_sans_couleurs(a, matrice(n, l), c)
        print(d)

    elif couleur :
        d = afficher_laby4(a, matrice(n, l), c)



## test
##genereaffichelabyDFS(20, 20, False, True, False)

















