from classes import *

def dijkstra(g, u, v) :
    """ dijkstra qui utilise la classe Tas pour faire une file de priorité
    entrée : un graphe g, et u et v le début et la fin du labyrinthe
    sortie : res : une liste de noeuds a colorier, et chemin : un dictionnaire dont les clés sont les noeuds du graophe et la valeur est le noeud qui permet de rejoindre le noeud en clé le plus rapidement possible"""
    inf = float('inf')
    debut = v

    dist = dict()

    noeuds = g.noeuds()

    for n in noeuds :
        dist[n] = inf

    file2 = Tas(Empty(), [u, 0], Empty())


    vus = dict()

    chemin = dict()

    for n in noeuds : # on initialise le tableau vus
        vus[n] = False
        if n == u :
            vus[n] = True
            

    while file2.taille() != 0 :
        ## on utilise un tas pour améliorer l'insertion et la recherche d'un minimum dans la file ! 
        s = file2.minimum() ## s est une liste de deux élements avec en premier indice le noeud et en second indice le poids
        file2 = file2.supprimer()
        
        vus[s[0]] = True

        for v in g.voisins(s[0]) :
            if not vus[v] :
                if dist[v] > s[1] + g.poids(s[0], v) :
                    dist[v] = s[1] + g.poids(s[0], v)
                    chemin[v] = s[0]
                    file2 = file2.ajouter([v, dist[v]])


    e = debut
    res = []

    while e != u :
        res.append(e)
        e = chemin[e]
    res.append(0)
    return res, chemin
            

  
    
