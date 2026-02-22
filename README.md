Le projet a été réalisé par Lia Biscafé et Raphaël Contri
Le projet nécessite l'installation de colorama, une librairie python (https://pypi.org/project/colorama/) qui permet de colorer le shell (pas le shell d'IDLE mais le terminal de l'ordinateur). Cette librairie est utilisée uniquement pour afficher le chemin le plus court du graphe en le rendant plus visible avec les couleurs. Il est aussi possible d'afficher le plus court sans couleurs, mais c'est moins lisible.


En quoi consiste le projet ? : 
Le projet consiste à créer un algorithme de génération de labyrinthe en pyhton, de créer une interface graphique et de pouvoir affiche le chemin le plus court entre deux points du labyrinthe (=> entre l'entrée et la sortie). Nous avons utilisé deux algorithmes différents de génération de labyrinthe : un méthode qui figure dans le TP et une autre méthode adaptée d'un algorithme du cours (kruskall)
-> la méthode du TP / mini projet est une sorte de parcours DFS aléatoire : On a un graphe G sous forme de rectangle, qui représente notre labyrinthe, avec des murs entre chaque case du labyrinthe. Le principe est de partir d'un noeud du graphe, et d'avancer dans une direction aléatoire dans le graphe. Si on passe d'une case 'a' à une case 'b' non visitée, on "casse" le mur qu'il y avait entre 'a' et 'b'. Si toutes les cases autour de nous ont déjà été visitées, on revient en arrière, jusqu'à trouver une nouvelle case non visitée autour de nous. 
-> L'autre méthode est adaptée de l'algorithme de kruskall du cours, qui consiste a créer des arbres couvrants non minimaux, mais aléatoires. Ainsi les arrêtes ne sont pas triées par ordre croissant de poids, chacune faisant le même poids et étant tirée aléatoirement à chaque itération de l'algorithme. 
=> Comparaison des deux méthodes : Les labyrinthes générés par Kruskall ont tendance a avoir des couloirs assez courts et beaucoup de culs de sacs. Le chemin le plus courts entre l'entrée et la sortie du labyrinthe a tendance à être "linéaire". Les labyrinthes générés par la méthode du sujet du projet crée des labyrinthes avec des couloirs plus "longs", et le chemin le plus court entre deux noeuds du graphe a tendance à être plus long que le chemin le plus court des graphes générés par Kruskall






Choix d'implémentations : 


1. Implémentation des labyrinthes : 
- Chaque labyrinthe est un graphe.
- Nous avons implémenté la méthode du DFS aléatoire en générant des graphes-labyrinthes représentés sous forme de matrice et nous avons utilisé l'autre méthode des graphes représentés par des dictionnaires. il n'y a pas de raison particulière à ce choix, ça nous a permis de nous entrainer à manipuler des graphes de manière différente. 
- Chaque noeud du labyrinthe est une case du labyrinthe et chaque case du labyrinthe est repérée par un nombre. Ainsi, par exemple, le labyrinthe suivant est un labyrinthe 4*4 avec 16 noeuds. 
|0 |1 |2 |3 |
|4 |5 |6 |7 |
|8 |9 |10|11|
|12|13|14|15|
Pour pouvoir accéder aux coordonnées d'un noeud, nous avons remarqué que nombre // (nombre de colonnes) donne la ligne du nombre, et nombre % (nombre de colonnes) donne la colonne du nombre.



2. Implémentation du plus court chemin : pour trouver le plus court chemin entre l'entrée et la sortie (l'entrée est toute en haut à gauche et la sortie est tout en bas à droite du labyrinthe), nous avons utilisé un algorithme de Dijkstra, vu en cours, en implémentant la file de priorité avec un tas pour rendre l'accès à l'élement minimal moins couteux. 

3. Implémentation de l'affichage : nous avons fait le choix d'afficher les labyrinthes dans la console / IDLE et non pas avec Pygame car... Pourquoi pas ? 
- Nous avons aussi ajouté la possibilité d'afficher les labyrinthes en train de se construire, car voir visuellement comment se construisent les labyrinthes aide à mieux comprendre comment fonctionnent les algorithmes, et permet de voir la différence entre les deux méthodes de générations de labyrinthes. Cependant l'animation de génération des labyrinthes peut être un peu longue avec de gros labyrinthes. Attention ! l'animation rend mieux dans le shell que dans idle ! 
- Puisque nous utilisons la console pour afficher les labyrinthes, il est impossible d'afficher correctement des labyrinthes qui possèdent plus de colonnes que la largeur de la fenêtre en nombre de caractères. Il est cependant possible d'afficher des labyrinthes qui possèdent davantage de lignes que la hauteur de la fenêtre en nombre de caractères. 
- Notre code est assez complexe : la principale difficulté de l'affichage a été qu'il est impossible d'afficher un mur et un chemin sur un même caractère. Chaque "case" du labyrinthe est ainsi représentée par une séquence de 4 caractères. Ces caractères sont les suivants : ██ pour les murs ou le chemin le plus court coloré , ## pour l'affichage non coloré des chemins les plus court, et '  ' pour un couloir. 
Les séquences de 4 caractères sont "████", "██##", "    ", "  ##" principalement. 
- Pour rendre l'affichage plus rapide (en mode non coloré), nous stockons tout l'affichage dans une seule chaine de caractère (au lieu de print ésparément chaque ligne)


4. Implémentation de l'interface : 
- Nous avons ajouté une petite interface (non graphique) qui demande à l'utilisateur les paramètres du labyrinthe qu'il souhaite générer. Cette interface est dans le Main.py. 



Le contenu de l'archive : 
- classes.py qui contient les classes graphes
- dijkstra2.py qui contient l'algorithme de Dijkstra
- Main.py qui permet de lancer l'interface de génération des labyrinthes 
- randomized_DFS.py qui permet de générer des labyrinthes avec la première méthode (celle du TP)
- randomized_Kruskall.py qui permet de générer des labyrinthes avec la méthode de Kruskall
- affichage.py qui permet d'afficher les labyrinthes 




 # labyrinthe
