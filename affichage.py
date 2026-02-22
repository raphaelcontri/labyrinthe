""" fichier qui ne fonctient que les fonctiosn de l'affichage du labyrinthe  pour l'affichage
on n'importe colorama que dans la fonction affiche_laby4 car cela permet de ne pas faire planter le programme de ceux qui n'ont pas installé la librairie"""
from classes import *

def afficher_laby4(g, matrice, noeuds) :
    ## refaire cette fonction avec colorama pour pouvoir afficher le chemib en couleur  
    """ permet d'afficher la matrice ligne par ligne (l'affichege est long dans idle mais assez court dans le terminal) avec le chemin réponse en coloré
    il faut bien penser a avoir installé collorama et executer cette focntion dans le terminal, pour pouvoir voir les couleurs !
    entére : le graphe g du labyrinthe, la matrice des dimensions du labyrinthe, et les noeuds sont les noeuds a colorier (un set de noeuds en fait), ie les noeuds du chemin le plus court
    """
    ## on a créé cette fonction par essais erreurs, ça a été assez compliqué d'afficher le chemin le plus court dans le labyrinthe sans que ce chemin ne rentre dans les murs.
    ## c'est pourquoi le code aurait pu surement être refactorisé. Mais comme nous avons peur de tout casser, nous préférons qu'il reste comme ça.
    ## le principe est le suivant : une ligne sur deux, il n'y a pas de murs horizontaux
    ## Par exemple :
    ##    ██                          ██                                      ██          ██
    ##    ██  ██████  ██████████████  ██  ██████████████  ██████████████████████  ██  ██████
    ## sur l'exemple ci dessus, sur la première ligne, il y a uniquement des murs verticaux, mais pas de murs horizontaux.
    ## c'est pourquoi nous devons traiter deux cas. (un qui commence en ligne 29 et un autre qui commence en ligne 68) : Chaque cas affiche une ligne 

    from colorama import Fore, Style, init ## on importe ici comme ça il n'y a pas d'erreurs si colorama n'a pas été installé. 

    l = len(matrice[0]) # longueur d'une ligne d'une matrice
    print("██↓↓ ", end = "")
    for i in range(1, l) :
        print("████", end = "")
    print()
    res = ""
    for e in matrice :
        for f in e :
        
            v = g.voisins(f)

            if f in noeuds :
                ## disjonction de cas suivant la situation :
                ## f-1 signifie considérer le noeud de gauche de f, f+l signifie considérer le noeud en dessous de f. 
                if (f - 1) in v and f + l not in v :
                    if f-1 not in noeuds and f-2 not in noeuds  : 
                        print(Fore.RED + "  ██" + Style.RESET_ALL, end = "")
                    elif f-1 not in noeuds and f-2 in noeuds and f-2 not in g.voisins(f-1) :
                        print(Fore.RED + "  ██" + Style.RESET_ALL, end = "")
                    else : 
                        print(Fore.RED + "████" + Style.RESET_ALL, end = "")
                        

                if (f-1) in v and f + l in v :
                    if (f-2) in v : 
                        print(Fore.RED + "  ██" + Style.RESET_ALL, end = "")
                    if (f-2) not in v :
                        print(Fore.RED + "████" + Style.RESET_ALL, end = "")
                if (f-1) not in v and f + l in v :
                    print("██" + Fore.RED + "██" + Style.RESET_ALL, end = "")
                if (f-1) not in v and f + l not in v :
                    print("██" + Fore.RED + "██" + Style.RESET_ALL, end = "")

            else :
                # disjonction de cas suivant la situation :
                if (f - 1) in v and f + l not in v :
                    print("    ", end = "")
                if (f-1) in v and f + l in v :
                    print("    ", end = "")
                if (f-1) not in v and f + l in v :
                    print("██  ", end = "")
                if (f-1) not in v and f + l not in v :
                    print("██  ", end = "")
        print("█", end = "")
        print()

        for f in e :
            v = g.voisins(f)

            # disjonction de cas suivant la situation :
            if (f - 1) in v and f + l not in v :
                print("████", end = "")
            if (f-1) in v and f + l in v :
                if f in noeuds :
                    if f + l in noeuds : 
                        print("██" + Fore.RED + "██" + Style.RESET_ALL, end = "")
                    else :
                        print("██" + Fore.RED + "  " + Style.RESET_ALL, end = "")
                        
                    
                else : print("██  ", end = "")
            if (f-1) not in v and f + l in v :
                if f in noeuds :
                    if f + l in noeuds : 
                        print("██" + Fore.RED + "██" + Style.RESET_ALL, end = "")
                    if f + l not in noeuds :
                        print("██" + Fore.RED + "  " + Style.RESET_ALL, end = "")
                        
                else:
                    print("██  ", end = "")
            if (f-1) not in v and f + l not in v :
                print("████", end = "")
        print("█", end = "")
        print()


def afficher_laby4_sans_couleurs(g, matrice, noeuds, explorateur = None) :
    ## refaire cette fonction avec colorama pour pouvoir afficher le chemin en couleur  
    """Se référer a la fonction afficher_laby4 car ces deux fonctionnent de manière très similaire.
    La seule différence est que comme cette fonction n'affiche pas la couleur, il est possible d'enregistrer
    la totalité de l'affichage dans une seule chaine de caractère, et de print cette chaine à la fin du programme,
    au lieu d'afficher autant de chaines de caractères qu'il y a de lignes.
    Cela signifie que l'afficha est beaucoup plus rapide.

    ajotu de nernière minute : explorateur est le noeud s qui est en train de construire le labyrinthe. C'est juste un effet visuel """
    l = len(matrice[0]) # longueur d'une ligne d'une matrice
    res = "██↓↓"
    
    for i in range(1, l) :
        res += "████"
    res += "\n"

    for e in matrice :

        for f in e :
            if f == explorateur :
                res += "CPES"
                continue
        
            v = g.voisins(f)

            if f in noeuds :

                # disjonction de cas suivant la situation :
                if (f - 1) in v and f + l not in v :
                    if f-1 not in noeuds and f-2 not in noeuds  : 
                        res += "  ##"
                    elif f-1 not in noeuds and f-2 in noeuds and f-2 not in g.voisins(f-1) :
                        res += "  ##"
                    else : 
                        res += "####"
                        


                if (f-1) in v and f + l in v :
                    if (f-2) in v : 
                        res += "  ##"
                    if (f-2) not in v :
                        res += "####"

                if (f-1) not in v and f + l in v :
                    res += "██##"

                if (f-1) not in v and f + l not in v :
                    res += "██##"


            else :
                # disjonction de cas suivant la situation :
                if (f - 1) in v and f + l not in v :
                    res += "    "
                if (f-1) in v and f + l in v :
                    res += "    "
                if (f-1) not in v and f + l in v :
                    res += "██  "
                if (f-1) not in v and f + l not in v :
                    res += "██  "


        res += "██" + "\n"
        for f in e :
            v = g.voisins(f)

            # disjonction de cas suivant la situation :
            if (f - 1) in v and f + l not in v :
                res += "████"
            if (f-1) in v and f + l in v :
                if f in noeuds :
                    if f + l in noeuds : 
                        res += "██##"
                    else :
                        res += "██  "
                        
                    
                else :
                    res += "██  "
            if (f-1) not in v and f + l in v :
                if f in noeuds :
                    if f + l in noeuds : 
                        res += "██##"
                    if f + l not in noeuds :
                        res += "██  "
                        
                else:
                    res += "██  "
            if (f-1) not in v and f + l not in v :
                res += "████"

        res += "██\n"
    return res[:-5] + "↓↓██" ## on enlève les derniers caractères qui correspondent à la srtie du labyrinthe ! 



