class GraphM :
    def __init__(self, N) :
        self.n = N
        self.adj = [[False for i in range(N)] for i in range(N)]

    def ajouter_arc(self, s1, s2) :
        self.adj[s1][s2] = True

    def supprimer_arc(self, s1, s2) :
        self.adj[s1][s2] = False

    def arc(self, s1, s2) :
        return self.adj[s1][s2]

    def voisins(self, s) :
        tmp = self.adj[s]
        res = list()
        for i in range(len(tmp)) : 
            if tmp[i] :
                res.append(i)
        return res

    def __str__(self) :
        res = ""
        for i in self.adj :
            for j in i :
                res += str(j)
                res += " | "
            res += '\n'
        return res

    def afficher(self) :
        res = ""
        for i in range(len(self.adj)) :
            res += str(i) + " -> "
            for j in range(len(self.adj[i])) :
                if self.adj[i][j] :
                    res += str(j) + " "
            res += "\n"

        print(res)

    def degre(self, s) :
        return sum(self.adj[s])

    def nb_arcs(self) :
        cpt = 0
        for i in range(len(self.adj)) :
            cpt += self.degre(i)
        return cpt

    def noeuds(self) :
        return [ i for i in range(len(self.adj))]
                

class GraphM_p :
    def __init__(self, N) :
        self.n = N
        self.adj = [[0 if i == j else float('inf') for i in range(N)] for j in range(N)]
        

    def ajouter_arc(self, s1, s2, poids) :
        self.adj[s1][s2] = poids

    def supprimer_arc(self, s1, s2) :
        self.adj[s1][s2] = float('inf')

    def arc(self, s1, s2) :
        return self.adj[s1][s2] != float('inf') and self.adj[s1][s2] != 0

    def voisins(self, s) :
        tmp = self.adj[s]
        res = list()
        for i in range(len(tmp)) : 
            if tmp[i] != 0 and tmp[i] != float("inf") :
                res.append(i)
        return res

    def __str__(self) :
        res = ""
        for i in self.adj :
            for j in i :
                res += str(j)
                res += " | "
            res += '\n'
        return res

    def afficher(self) :
        res = ""
        for i in range(len(self.adj)) :
            res += str(i) + " -> "
            for j in range(len(self.adj[i])) :
                if self.adj[i][j] != float('inf') and self.adj[i][j] != 0 :
                    if self.adj[i][j] == float('inf') :
                        res += "inf"
                    else : 
                        res += str(j) + " "
            res += "\n"

        print(res)

    def degre(self, s) :
        cpt = 0
        for i in range(len(self.adj[s])) :
            if self.adj[s][i] != float('inf') and self.adj[i][j] != 0 :
                cpt += 1
        return cpt

    def nb_arcs(self) :
        cpt = 0
        for i in range(len(self.adj)) :
            cpt += self.degre(i)
        return cpt

    def nb_sommets(self) :
        return len(self.adj)

    def poids(self, s1, s2) :
        return self.adj[s1][s2]

    def noeuds(self) :
        return [ i for i in range(len(self.adj)) ]


class GraphD :
    def __init__(self) :
        self.adj = dict()

    def ajouter_sommet(self, s) :
        self.adj[s] = set()

    def ajouter_noeud(self, s) :
        self.adj[s] = set()

    def ajouter_arc(self, s1, s2) :
        self.adj[s1].add(s2)
        #self.adj[s2].add(s1)

    def arc(self, s1, s2) :
        return s2 in self.adj[s1]

    def voisins(self, s) :
        res = []
        for i in self.adj[s] :
            res.append(i)

        return res

    def __str__(self):
        return str(self.adj)

    def afficher(self) :
        res = ""
        for i in self.adj :
            res += str(i) + " "
            res += str(self.adj[i])
            res += '\n'

        print(res)


    def nb_arcs(self) :
        cpt = 0
        for i in self.adj :
            for j in self.adj[i] :
                cpt += 1
        return cpt

    def nb_sommets(self) :
        return len(self.adj)

    def supprimer_arc(self, s1, s2) :
        if s2 in self.adj[s1] :
            self.adj[s1].remove(s2)
    







class GraphD_p :
    def __init__(self) :
        self.adj = dict()

    def ajouter_sommet(self, s) :
        self.adj[s] = set()

    def ajouter_arc(self, s1, s2, poids) :
        self.adj[s1].add((s2, poids))
        #self.adj[s2].add(s1)

    def arc(self, s1, s2) :
        for e in self.adj[s1] :
            if e[0] == s2 :
                return True
        return False

    def voisins(self, s) :
        res = []
        for i in self.adj[s] :
            res.append(i[0])

        return res

    def __str__(self):
        return str(self.adj)

    def afficher(self) :
        res = ""
        for i in self.adj :
            res += str(i) + " "
            res += str(self.adj[i])
            res += '\n'

        print(res)


    def nb_arcs(self) :
        cpt = 0
        for i in self.adj :
            for j in self.adj[i] :
                cpt += 1
        return cpt

    def nb_sommets(self) :
        return len(self.adj)

    def supprimer_arc(self, s1, s2) :
        if s2 in self.adj[s1] :
            self.adj[s1].remove(s2)

    def poids(self, s1, s2) :
        for e in self.adj[s1] :
            if e[0] == s2 :
                return e[1]
        return float("inf")


    def noeuds(self) :
        return list(self.adj.keys())
    


class Noeud :
    def __init__(self, g, v, d) :
        self.gauche = g
        self.droite = d
        self.val = v

class Empty :
    """ permet de gérer les cas de base de la classe Tas """

    def __init__(self) :
        pass

    def fusion(self, other) :
        if isinstance(self, Empty) :
            return other
        elif isinstance(other, empty) :
            return self

    def infixe(self) :
        return ""


    def minimum(self) :
        return None

    def appartient(self, x) :
        return False

    def appartient_indicatif(self, x) :
        return False

    def taille(self) :
        return 0

    def hauteur(self) :
        return 0

    def ajouter(self, avion) :
        return Tas(Empty(), avion, Empty())

    def estTas(self) :
        return True

    def estVide(self) :
        return

    def delete(self) :
        return Empty()

class Tas :
    """ On a repris la classe Tas du projet Avion !  """
    def __init__(self, g, v, d) :
        self.gauche = g
        self.val = v
        self.droite = d



    
    def fusion(self, other) :
        if isinstance(self, Empty) :
            return other
        elif isinstance(other, Empty) :
            return self

        else :
        
            if self.val[1] < other.val[1] :
                return Tas(self.droite.fusion(other), self.val, self.gauche)

            else :
                return Tas(other.droite.fusion(self), other.val, other.gauche)


    def infixe(self) :
        return "(" + self.gauche.infixe() + str(self.val) + self.droite.infixe() + ")"

    def minimum(self) :
        return self.val

    def appartient(self, x) :
        if self.val == x :
            return True

        else :
            return self.gauche.appartient(x) or self.droite.appartient(x)



    def taille(self) :
        return 1 + self.gauche.taille() + self.droite.taille()


    def hauteur(self) :
        return 1 + max(self.droite.hauteur(), self.gauche.hauteur())


    def ajouter(self, avion) :
        """ ici, avion est un objet avion """
        return self.fusion(Tas(Empty(), avion, Empty()))

    def supprimer(self) :
        return self.gauche.fusion(self.droite)

    def estTas(self) :
        if not isinstance(self.gauche, Empty) and not isinstance(self.droite, Empty) : 
            if self.droite.val[1] < self.val[1] or self.gauche.val[1] < self.val[1] :
                return False
            else :
                return self.droite.estTas() and self.gauche.estTas()

        if isinstance(self.gauche, Empty) and not isinstance(self.droite, Empty) :
            if self.droite.val[1] < self.val[1] :

                return False
            else :
                return self.droite.estTas()

        if not isinstance(self.gauche, Empty) and isinstance(self.droite, Empty) :
            if self.gauche.val[1] < self.val[1] :

                return False
            else :
                return self.gauche.estTas()

        if isinstance(self.gauche, Empty) and isinstance(self.droite, Empty) :
            return True


    def estVide(self) :
        return self.taille() == 0

    def delete(self, x) :
        """ permet de supprimer un avion dans la file à partir de son indicatif """
        if self.val.indicatif == x :
            return self.gauche.fusion(self.droite)

        else :
            return Tas(self.gauche.delete(x), self.val, self.droite.delete(x))




                
            
