import numpy as np
import random
from matplotlib import pyplot as plt
from IPython.display import clear_output
import time
import copy as cp

def generateRandomInstances(n,k):
    if not type(n) is int or not type(k) is int:
        raise TypeError("Seulement des entiers sont permis") 
    if k <= 0 or k>5:
        raise Exception("Le nombre de robots doit être un entier compris entre 1 et 5") 
    if n<8:
        raise Exception("La taille du plateau doit être supérieure ou égale à 8") 
    if n%2!=0:
        raise Exception("La taille du plateau doit être paire") 
        
    cellules = np.zeros((n,n), dtype=int)
    verticaux = np.zeros((n,n-1), dtype=int)
    horizontaux = np.zeros((n-1,n), dtype=int)
    
    #on place des murs verticaux sur la première et dernière ligne (on en place n/4 aléatoirement)
    
    nb=n//4
    
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        verticaux[0,lv[i]]=1
        
    lv=random.sample(range(0,n-1), nb)  
    for i in range(nb):
        verticaux[n-1,lv[i]]=1 
        
    #on place des murs horizontaux sur la première et dernière colonne (on en place n/4 aléatoirement)
    
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        horizontaux[lv[i],0]=1
        
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        horizontaux[lv[i],n-1]=1
        
    
    #on place les doubles murs. On en place 1 pour 1 sous-ensemble de carré de 4 cellules sur deux (sans compter les lignes et colonnes du bord)
        
    #on parcourt les coins supérieurs gauches de chacun des carrés de 4 cellules
    
    l = [i for i in range(1,n-2) if (i-1)%4==0]
    
    for  i in l:
        for j in l:
            choixh=random.randint(0,1)
            choixv=random.randint(0,1)
            choixa=random.randint(0,1)
            if choixa==0:
                horizontaux[i+choixv-1,j+choixh]=1
                verticaux[i+choixv,j+choixh-1]=1
            else:
                horizontaux[i+choixv,j+choixh]=1
                verticaux[i+choixv,j+choixh]=1
                    
    #on ajoute un ilot central

    horizontaux[n//2-2,n//2-1]=1
    horizontaux[n//2-2,n//2]=1
    horizontaux[n//2,n//2-1]=1
    horizontaux[n//2,n//2]=1
    verticaux[n//2-1,n//2-2]=1
    verticaux[n//2,n//2-2]=1
    verticaux[n//2-1,n//2]=1
    verticaux[n//2,n//2]=1

    #on place k robots au hasard (noté 1,2,...,k), mais pas dans l'ilot central. Le robot 1 sera le robot devant atteindre la cible but.

    for i in range(1,k+1):
        posok=False
        while not posok:
            abs=random.randint(0,n-1)
            ord=random.randint(0,n-1)
            #pas dans l'ilot central
            if not((abs==(n//2-1) and ord==(n//2-1)) or (abs==(n//2-1) and ord==(n//2)) or (abs==(n//2) and ord==(n//2-1)) or (abs==(n//2) and ord==(n//2))):
                if (cellules[abs,ord]==0):
                    cellules[abs,ord]=i
                    posok=True
        
    #choix d'une cible but

    posok=False
    it=1
    while not posok:
        butx=random.randint(1,n-2)
        buty=random.randint(1,n-2)
        #pas dans l'ilot central
        if not((butx==(n//2-1) and buty==(n//2-1)) or (butx==(n//2-1) and buty==(n//2)) or (butx==(n//2) and buty==(n//2-1)) or (butx==(n//2) and buty==(n//2))):
            if cellules[butx,buty]==0:  #un robot n'est pas sur la cible but
                #on vérifie que l'on est dans un "coin"
                if (((horizontaux[butx-1,buty]==1) or (horizontaux[butx,buty]==1)) and ((verticaux[butx,buty-1]==1) or (verticaux[butx,buty]==1))):
                    cellules[butx,buty]=-1
                    posok=True
        
    return cellules,verticaux,horizontaux


    
def showgrid(n,cellules,verticaux,horizontaux):         
    plt.grid()    

    plt.xlim([0, n])
    plt.ylim([0, n])
   
    plt.xticks(range(n+1))
    plt.yticks(range(n+1))
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    
    scolor=["blue","black","green","yellow","red"]
 
    for i in range(n):
        for j in range(n):
            s=""
            if cellules[i][j]>0:
                s=s+'r'+str(cellules[i][j]) 
                plt.text(j,n-i-1,s, fontsize=220//n,color=scolor[cellules[i,j]-1])
            elif cellules[i][j]==-1:                
                plt.text(j,n-i-1,'t', fontsize=220//n,color='blue')
    
    for i in range(n):
        for j in range(n-1):
            if verticaux[i][j]==1:
                p1=[j+1,j+1]
                p2=[n-i,n-i-1]
                plt.plot(p1,p2,color='black',linewidth=3)
                
    for i in range(n-1):
        for j in range(n):
            if horizontaux[i][j]==1:
                p1=[j,j+1]
                p2=[n-i-1,n-i-1]
                plt.plot(p1,p2,color='black',linewidth=3)
                
    ax.axes.xaxis.set_ticklabels([])
    ax.axes.yaxis.set_ticklabels([])
    plt.grid(True)
                
    plt.show()
    #plt.savefig('exemple.png')


#Question 4

def rencontre_obstacle(n, x, y, xt, yt, cellules, murs, direction)->bool:
    """
    Fonction qui vérifie si le robot rencontre un obstacle
    n : taille de la grille
    x, y : position actuelle du robot
    xt, yt : position suivante du robot
    cellules : matrice des cellules
    murs : murs verticaux ou horizontaux
    direction : direction du mouvement
    Return : True si le robot rencontre un obstacle, False sinon
    """
    if (xt<0 or yt<0 or xt>=n or yt>=n):
        return True
    if (cellules[xt][yt]!=0 and cellules[xt][yt]!=-1):
        return True
    if direction == "gauche":
        if murs[x][y-1]==1:
            return True
    if direction == "droite":
        if murs[x][y]==1:
            return True
    if direction == "haut":
        if murs[x-1][y]==1:
            return True
    if direction == "bas":
        if murs[x][y]==1:
            return True
    return False

def maj_pos(r, x, y, xt, yt, cellules):
    """
    Met à jour la position du robot
    r : robot
    x, y : position actuelle du robot
    xt, yt : position suivante du robot
    cellules : matrice des cellules
    Return : matrice des cellules mise à jour
    """
    cellules[x][y] = 0
    cellules[xt][yt] = r
    return cellules

def explore_gauche(n, r, x, y, cellules, verticaux):
    """
    Exploration gauche
    n : taille de la grille
    r : robot
    x, y : position actuelle du robot
    cellules : matrice des cellules
    verticaux : murs verticaux
    Return : nouvelle position du robot, fait (True si le robot a bougé, False sinon)
    """
    # Exploration gauche
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n, x, y, xt, yt-1, cellules, verticaux, "gauche"):
        
        xt = x
        yt = y-1
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_bas(n, r, x, y, cellules, horizontaux):
    """
    Exploration bas
    n : taille de la grille
    r : robot
    x, y : position actuelle du robot
    cellules : matrice des cellules
    horizontaux : murs horizontaux
    Return : nouvelle position du robot, fait (True si le robot a bougé, False sinon)
    """
    # Exploration bas
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt+1, yt, cellules, horizontaux, "bas"):
        
        xt = x+1
        yt = y
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_droite(n, r, x, y, cellules, verticaux):
    """
    Exploration droite
    n : taille de la grille
    r : robot
    x, y : position actuelle du robot
    cellules : matrice des cellules
    verticaux : murs verticaux
    Return : nouvelle position du robot, fait (True si le robot a bougé, False sinon)
    """
    # Exploration droite
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt, yt+1, cellules, verticaux, "droite"):
        
        xt = x
        yt = y+1
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_haut(n, r, x, y, cellules, horizontaux):
    """
    Exploration haut
    n : taille de la grille
    r : robot
    x, y : position actuelle du robot
    cellules : matrice des cellules
    horizontaux : murs horizontaux
    Return : nouvelle position du robot, fait (True si le robot a bougé, False sinon)
    """
    # Exploration haut
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt-1, yt, cellules, horizontaux, "haut"):
        
        xt = x-1
        yt = y
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
       
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait


def recherche_arborescente(m, cellules, verticaux, horizontaux, render=False):
    """
    Recherche arborescente en largeur pour trouver une solution optimale
    m : nombre de mouvements maximum
    cellules : matrice des cellules
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    render : affichage de la solution
    """
    n = len(cellules)
    r = 1 # robot 1 
    but = np.where(cellules==-1)
    # coordonnées de la cible
    butx = but[0][0]
    buty = but[1][0]
    depart = np.where(cellules == 1)
    # coordonnées de départ
    x = depart[0][0]
    y = depart[1][0]
    cout = 0
    tmp = np.copy(cellules)
    path = []
    path.append((x, y))
    best_path = []
    last_move = ""
    queue = [(tmp, x, y, cout, path, last_move)]
    min_cost = float('inf')
    
    while queue:
        current, x, y, cost, path, last_move = queue.pop(0) # on récupère le premier élément de la file
        if cost > m or cost >= min_cost: # on arrête si on a dépassé le nombre de mouvements maximum ou si on a déjà trouvé un chemin plus court
            break
        
        if x == butx and y == buty: # on a atteint la cible
            min_cost = min(min_cost, cost) # on met à jour le coût minimum
            if min_cost == cost: # on met à jour le meilleur chemin
                best_path = path
            continue
        
        tmp = np.copy(current)
        
        # Exploration gauche
        if last_move != "droite":
            xt, yt, fait = explore_gauche(n, r, x, y, tmp, verticaux)
            if fait:
                queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)], "gauche"))
            
            tmp = np.copy(current)
        
        # Exploration bas
        if last_move != "haut":
            xt, yt, fait = explore_bas(n, r, x, y, tmp, horizontaux)
            if fait:
                queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)], "bas"))
            
            tmp = np.copy(current)
        
        # Exploration droite
        if last_move != "gauche":
            xt, yt, fait = explore_droite(n, r, x, y, tmp, verticaux)
            if fait:
                queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)], "droite"))
            
            tmp = np.copy(current)
        
        # Exploration haut
        if last_move != "bas":
            xt, yt, fait = explore_haut(n, r, x, y, tmp, horizontaux)
            if fait:
                queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)], "haut"))
    
    # if min_cost != float('inf'):
    #     # on affiche la solution si elle existe
    #     if render:
    #         show_solution(n, cellules, verticaux, horizontaux, best_path)
    # else:
    #     print("Pas de solution trouvée pour", m, "mouvements")
    
    return min_cost, best_path

def show_solution(n, cellules, verticaux, horizontaux, path):
    """ Affiche graphiquement la solution trouvée
    """
    
    tmp = np.copy(cellules)
    try:
        x, y = path[0]
        for xt, yt in path[1:]:
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            time.sleep(0.5)
            tmp = maj_pos(1, x, y, xt, yt, tmp)
            print(x, y)
            x, y = xt, yt
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        print("Solution trouvée")
    except:
        print("Pas de solution trouvée")

#Question 5

def recherche_multi_arborescente(m, cellules, verticaux, horizontaux, k, render=False):
    """
    Recherche arborescente en largeur pour trouver une solution optimale
    m : nombre de mouvements maximum
    cellules : matrice des cellules
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    k : nombre de robots
    render : affichage de la solution
    """
    born_sup, path1 = recherche_arborescente(m, cellules, verticaux, horizontaux, render=False)
    if born_sup != float('inf'):
        m = born_sup
    n = len(cellules)
    but = np.where(cellules==-1)
    # coordonnées de la cible
    butx = but[0][0]
    buty = but[1][0]
    
    cout = 0
    tmp = np.copy(cellules)
    
    queue = []
    min_cost = m
    
    path = {i : [] for i in range(1, k+1)}
    path[1] = path1
    for i in range(2, k+1):
        depart = np.where(cellules == i)
        x = depart[0][0]
        y = depart[1][0]
        path[i] = [(x, y)]
        queue.append((tmp, cout, path))
    best_path = cp.copy(path)
    while queue:
        current, cost, path = queue.pop(0) # on récupère le premier élément de la file
        if cost > m or cost >= min_cost-1: # on arrête si on a dépassé le nombre de mouvements maximum ou si on a déjà trouvé un chemin plus court
            break
        #if x == butx and y == buty: # on a atteint la cible
            continue
        if np.isin(-1, current): # on verifie si la cible n'est pas bloquée par un robot
            tmp = np.copy(current)
            cost_bleu, path_bleu = recherche_arborescente(min_cost-cost, tmp, verticaux, horizontaux, render=False)
            cost_all = cost + cost_bleu
            if cost_all < min_cost:
                best_path = cp.copy(path)
                min_cost = cost_all
                best_path[1] = path_bleu
        for r in range(2, k+1):
            tmp = np.copy(current)
            x, y = path[r][-1]
            # Exploration gauche
            xt, yt, fait = explore_gauche(n, r, x, y, tmp, verticaux)
            if fait:
                new_path = cp.copy(path)
                new_path[r] = path[r] + [(xt, yt)]
                queue.append((tmp, cost+1, new_path))
            
            tmp = np.copy(current)
            
            # Exploration bas
            xt, yt, fait = explore_bas(n, r, x, y, tmp, horizontaux)
            if fait:
                new_path = cp.copy(path)
                new_path[r] = path[r] + [(xt, yt)]
                queue.append((tmp, cost+1, new_path))
                
            tmp = np.copy(current)
            
            # Exploration droite
            xt, yt, fait = explore_droite(n, r, x, y, tmp, verticaux)
            if fait:
                new_path = cp.copy(path)
                new_path[r] = path[r] + [(xt, yt)]
                queue.append((tmp, cost+1, new_path))
                
            tmp = np.copy(current)
            
            # Exploration haut
            xt, yt, fait = explore_haut(n, r, x, y, tmp, horizontaux)
            if fait:
                new_path = cp.copy(path)
                new_path[r] = path[r] + [(xt, yt)]
                queue.append((tmp, cost+1, new_path))
        
            
    if min_cost >= m:
        print("Pas de solution inférieure à", m, "mouvements")
    # on affiche la solution si elle existe
    if render:
        show_solution_multi(n, cellules, verticaux, horizontaux, k, best_path)
    
    return min_cost, best_path

def show_solution_multi(n, cellules, verticaux, horizontaux, k, path):
    """ Affiche graphiquement la solution trouvée
    """
    tmp = np.copy(cellules)
    for r in path:
        if path[r] and r != 1:
            x, y = path[r][0]
            for xt, yt in path[r][1:]:
                clear_output(wait=True)
                showgrid(n,tmp,verticaux,horizontaux)
                time.sleep(0.5)
                tmp = maj_pos(r, x, y, xt, yt, tmp)
                print(x, y)
                x, y = xt, yt
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            print("Solution trouvée pour le robot", r)
    x, y = path[1][0]
    for xt, yt in path[1][1:]:
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        time.sleep(0.5)
        tmp = maj_pos(1, x, y, xt, yt, tmp)
        print(x, y)
        x, y = xt, yt
    clear_output(wait=True)
    showgrid(n,tmp,verticaux,horizontaux)
    print("Solution trouvée pour le robot 1")

#*******************************Partie 2*********************************

#Question 9

# Avec heuristique h1 on a : 
#- 2 si le robot et la cible ne sont pas sur la meme ligne ou colonne.
#- 1 si le robot et la cible sont sur la meme cible ou colonne.
#- 0 si le robot et la cible sont sur la meme case.


def h1(position, cible): 
    """ 
    Heuristique h1
    position : tuple (ligne, colonne) du robot
    cible : tuple (ligne, colonne) de la cible
    """


    ligne, col = position

    ciblex = cible[0][0]
    cibley = cible[1][0]


    if ligne != ciblex and col != cibley: # Si le robot et la cible ne sont pas sur la même ligne ou colonne
        return 2
    elif ligne == ciblex and col == cibley: # Si le robot et la cible sont sur la même case
        return 0
    else:
        return 1 # Si le robot et la cible sont sur la même ligne ou colonne

def majCellules(cellules, etat_dev):
    """ Met à jour les cellules en fonction de l'état développé, utile pour bien prendre en compte que le robot 1 a bougé"""
    cellulesTmp = cellules.copy()
    coord1 = np.where(cellules == 1) # Position du robot 1
    coord1_x, coord1_y = (coord1[0][0], coord1[1][0]) # Coordonnées du robot 1

    coord_x, coord_y = etat_dev[1] # Coordonnées de l'état développé
    
    cellulesTmp[coord1_x][coord1_y] = 0 # on met l'ancien emplacement du robot à 0 sur la carte
    cellulesTmp[coord_x][coord_y] = 1 # on met le nouvel emplacement du robot à 1 sur la carte

    return cellulesTmp


# Définition de la fonction A*
def A_star(cellules, verticaux, horizontaux):
    """
    A* pour trouver le chemin optimal avec h1
    cellules : matrice des cellules
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    """

    i=0 # Compteur pour éviter une boucle infinie
    path = [] # Chemin à retourner
    n = len(cellules) 
    m = (n*n)/5 # Nombre max pour pas trop d'itérations (à ajuster si besoin)
    copCellules = np.copy(cellules) 
    position = np.where(cellules == 1) # Position de départ
    cible = np.where(cellules == -1) # Position de la cible
    r = 1 # Robot 1
    
    etat_dev = (0, (position[0][0], position[1][0])) # Etat de départ qu'on developpe
    etat_fils = [] # Liste des états fils de la forme (cout, position, posParent)

    etat_ouverts = [] # Liste des états ouverts de la forme (cout, position, posParent)

    # Liste des états fermés de la forme (cout, position, posParent) 
    # ATTENTION le premier etat_fermes est la position de départ le seul de la forme (cout, position), il ne possede pas de parent
    etat_fermes = [] 
    etat_fermes.append(etat_dev) # On ajoute l'état de départ à la liste des états fermés, d'ou la forme (cout, position)

    # On explore les 4 directions possibles qu'on ajoutera à la liste des états fils
    x,y,_ = explore_haut(n, r, position[0][0], position[1][0], copCellules, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1])) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,_ = explore_bas(n, r, position[0][0], position[1][0], copCellules, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1])) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,_ = explore_gauche(n, r, position[0][0], position[1][0], copCellules, verticaux)
    etat_fils.append((1, (x, y), etat_dev[1])) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,_ = explore_droite(n, r, position[0][0], position[1][0], copCellules, verticaux)
    etat_fils.append((1, (x, y), etat_dev[1])) # On ajoute l'état parent

    for etat,index in zip(etat_fils, range(len(etat_fils))): # On ajoute les états fils à la liste des états ouverts
        if etat[1] == cible: # Si on a atteint la cible
            path.append((position[0][0], position[1][0]))
            path.append((cible[0][0],cible[1][0]))
            coutG = len(path)-1
            return path, coutG  # On termine la recherche et on retourne le chemin et le cout, ici forcement 2, comme on trouve la cible dans un etat fils de l'etat de depart
        
        etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1], etat[2])) # On ajoute le coût de l'heuristique h1
            
    """print(f"etat_ouverts debut = {etat_ouverts}") """
    

    while etat_ouverts!=[] and i<m: # Tant qu'il y a des états ouverts et qu'on a pas dépassé le nombre max d'itérations

        min = etat_ouverts[0][0] # On initialise le coût minimum
        etat_min = etat_ouverts[0] # On initialise l'état minimum
        for ouvert in etat_ouverts: 
            for ferme in etat_fermes: 
                # On cherche le coût minimum et on vérifie que l'état n'est pas déjà fermé
                # peut etre un probleme si le cout de l'etat est inferieur a celui de l'etat fermé si ce sont les memes
                if ouvert[0] < min and ferme[1] != ouvert[1]: 
                    min = ouvert[0]
                    etat_min = ouvert # On récupère l'état minimum, futur etat à developper

        """print(f"min = {min}, etat_min = {etat_min}")"""

        etat_ouverts.remove(etat_min) # On retire l'état minimum de la liste des états ouverts
        etat_fermes.append(etat_min) # On ajoute l'état minimum à la liste des états fermés
        etat_dev = etat_min # On met à jour l'état à développer
        etat_fils = [] # On réinitialise la liste des états fils

        copCellules = majCellules(cellules, etat_dev)

        """print(f"etat_dev = {etat_dev}")"""
        copCellules = majCellules(cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        # On explore les 4 directions possibles qu'on ajoutera à la liste des états fils comme precedemment        
        x,y,_ = explore_haut(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1])) # On ajoute l'état parent
        copCellules = majCellules(cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,_ = explore_bas(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1])) # On ajoute l'état parent
        copCellules = majCellules(cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,_ = explore_gauche(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1])) # On ajoute l'état parent
        copCellules = majCellules(cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,_ = explore_droite(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1])) # On ajoute l'état parent

        """print(f"etat_fils = {etat_fils}")

        print(f"etat_fermes = {etat_fermes}")"""
        
        for etat,index in zip(etat_fils, range(len(etat_fils))):
            if etat[1] == cible: # Si on a atteint la cible
                path.append((cible[0][0],cible[1][0])) # On ajoute la cible au path
                path.append(etat_dev[1]) # On ajoute l'état qui developpé a trouvé la cible
                etat_tmp = etat_dev[2] # On récupère son état parent
                while True : # il faut reparcourir toute la liste des etats fermes pour retrouver le chemin, donc while True
                    for etatf in etat_fermes:
                        if etat_tmp == (position[0][0], position[1][0]): # Si on arrive à la position de départ, on sort grace au break
                            print(f"i = {i}")
                            break
                        elif etatf[1] == etat_tmp: # sinon on cherche l'etat parent dans la liste des etats fermes
                            path.append(etatf[1]) # on ajoute l'etat parent au path
                            etat_tmp = etatf[2] # on récupère le nouvel etat parent
                            # continue 
                    else:
                        continue # On continue la boucle while
                    break # On sort du while grace au break precedent qui amene ici
                    
                path.append((position[0][0], position[1][0])) # On ajoute la position de départ en fin de liste
                path.reverse() # On inverse le chemin
                coutG = len(path)-1  # On calcule le cout du chemin
                return path, coutG  # On termine la recherche et on retourne le chemin
            
            etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1], etat[2])) # On ajoute le coût de l'heuristique h1 si la cible n'est pas atteinte
            
        
        
        for etatO in etat_ouverts: # On retire les états ouverts qui sont dans les états fermés
            for etatF in etat_fermes:
                if etatO[1] == etatF[1] and any(etat[1] == etatO[1] for etat in etat_ouverts) and etatO in etat_ouverts:
                    etat_ouverts.remove(etatO)
                    
                    
        """print(f"etat_ouverts = {etat_ouverts}")"""

        i+=1
        

    print(f"i = {i}")

    return [], 0  # Si aucun chemin n'est trouvé


def explore_gaucheH2(n, r, x, y, cellules, verticaux, horizontaux, evalH2,i, render=False):
    # Exploration gauche
    fait = False
    xt = x
    yt = y
    evalH2tmp = np.copy(evalH2)
    while not rencontre_obstacle(n, x, y, xt, yt-1, cellules, verticaux, "gauche"):
        
        xt = x
        yt = y-1

        if evalH2tmp[xt][yt]==0:
            evalH2tmp[xt][yt]=1+i
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("gauche")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return evalH2tmp


def explore_basH2(n, r, x, y, cellules, verticaux, horizontaux, evalH2,i, render=False):
    # Exploration bas
    fait = False
    xt = x
    yt = y
    evalH2tmp = np.copy(evalH2)
    while not rencontre_obstacle(n,  x, y, xt+1, yt, cellules, horizontaux, "bas"):
        
        xt = x+1
        yt = y

        if evalH2tmp[xt][yt]==0:
            evalH2tmp[xt][yt]=1+i
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("bas")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return evalH2tmp


def explore_droiteH2(n, r, x, y, cellules, verticaux, horizontaux, evalH2, i , render=False):
    # Exploration droite
    fait = False
    xt = x
    yt = y
    evalH2tmp = np.copy(evalH2)
    while not rencontre_obstacle(n, x, y, xt, yt+1, cellules, verticaux, "droite"):
        
        xt = x
        yt = y+1

        if evalH2tmp[xt][yt]==0:
            evalH2tmp[xt][yt]=1+i
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("droite")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return evalH2tmp


def explore_hautH2(n, r, x, y, cellules, verticaux, horizontaux, evalH2, i, render=False):
    # Exploration haut
    fait = False
    xt = x
    yt = y
    evalH2tmp = np.copy(evalH2)
    while not rencontre_obstacle(n,  x, y, xt-1, yt, cellules, horizontaux, "haut"):
        
        xt = x-1
        yt = y

        if evalH2tmp[xt][yt]==0:
            evalH2tmp[xt][yt]=1+i
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("haut")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return evalH2tmp



def evaluation_H2(cellules, verticaux, horizontaux):
    """
    Evaluation de l'heuristique h2 pour toute la carte de cellules
    cellules : matrice des cellules
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    """


    evalH2 = np.zeros((len(cellules), len(cellules)))
    position = np.where(cellules == 1) # Position de départ
    copCellules = np.copy(cellules)
    n = len(cellules)
    r = 1 # Robot 1

    i = 0 # pour incrementer l'evaluation de h2 

    evalH2 = explore_hautH2(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux, evalH2, i)
    evalH2 = explore_basH2(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux, evalH2, i)
    evalH2 = explore_gaucheH2(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux, evalH2, i)
    evalH2 = explore_droiteH2(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux, evalH2, i)

    while i<10:
        i+=1

        dev = np.where(evalH2 == i)

        for pos_x, pos_y in zip(dev[0], dev[1]):
            evalH2 = explore_hautH2(n, r, pos_x, pos_y, copCellules, verticaux, horizontaux, evalH2, i)
            evalH2 = explore_basH2(n, r, pos_x, pos_y, copCellules, verticaux, horizontaux, evalH2, i)
            evalH2 = explore_gaucheH2(n, r, pos_x, pos_y, copCellules, verticaux, horizontaux, evalH2, i)
            evalH2 = explore_droiteH2(n, r, pos_x, pos_y, copCellules, verticaux, horizontaux, evalH2, i)
            

    evalH2[position[0][0]][position[1][0]] = 0
    

    return evalH2


def obstacle_H2(xy1, xy2, verticaux, horizontaux):
    """
    Vérifie s'il n'y a pas de murs entre deux positions.
    xy1 : tuple (ligne, colonne) de la position du robot
    xy2 : tuple (ligne, colonne) de la position de la destination du robot
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    """

    if xy1 == xy2:
        return False

    x1, y1 = xy1
    x2, y2 = xy2

    direction = ""
    if x1>x2:
        direction = "haut"
    elif x1<x2:
        direction = "bas"
    elif y1>y2:
        direction = "gauche"
    elif y1<y2:
        direction = "droite"

    # y_min = min(y1, y2)
    # y_max = max(y1, y2)

    # pour que le for fonctionne dans les deux sens
    # x_min = min(x1, x2)
    # x_max = max(x1, x2)

    # Vérification de la direction du déplacement
    if x1 == x2:  # Déplacement horizontal
        if direction == "gauche":
            for m in range(y2,y1):
                if verticaux[x1][m] == 1:
                    return True
        elif direction == "droite":
            for m in range(y1,y2):
                if verticaux[x1][m] == 1:
                    return True
            
    elif y1 == y2:  # Déplacement vertical
        if direction == "haut":
            for m in range(x2,x1):
                if horizontaux[m][y1] == 1:
                    return True
        elif direction == "bas":
            for m in range(x1,x2):
                if horizontaux[m][y1] == 1:
                    return True
    elif x1 != x2 and y1 != y2: # Si les positions ne sont pas alignées horizontalement ou verticalement
        return True
    
    return False



def A_star_h2(cellules, verticaux, horizontaux):
    """
    Algorithme A* avec l'heuristique h2
    """

    evalH2 = evaluation_H2(cellules, verticaux, horizontaux)
    cible = np.where(cellules == -1)
    position = np.where(cellules == 1)
    i = 0
    etat_fils = []
    etat_ouverts = []
    etat_fermes = []
    path = []
    evalCible = int(evalH2[cible[0][0]][cible[1][0]])

    """print(f"evalCible = {evalCible}") """

    etat_dev = (0, (position[0][0], position[1][0])) # Etat de départ qu'on developpe
    etat_fermes.append(etat_dev) # On ajoute l'état de départ à la liste des états fermés, d'ou la forme (cout, position)

    fils = np.where(evalH2 == (etat_dev[0]+1))

    for pos_x, pos_y in zip(fils[0], fils[1]):
        if cible[0][0] == pos_x and cible[1][0] == pos_y:
            path.append((position[0][0], position[1][0]))
            path.append((cible[0][0],cible[1][0]))
            print(f"i = {i}")
            return path, evalCible
        if evalH2[pos_x][pos_y] == 1:
            etat_fils.append((1,(pos_x, pos_y), (position[0][0], position[1][0])))
            etat_ouverts.append((1,(pos_x, pos_y), (position[0][0], position[1][0])))
        

    """print(f"etat_fils = {etat_fils}")
    print(f"etat_ouverts = {etat_ouverts}")"""


    while etat_ouverts!=[]:

        i+=1
        
        min = etat_ouverts[0][0] # On initialise le coût minimum
        etat_min = etat_ouverts[0] # On initialise l'état minimum
        for ouvert in etat_ouverts: 
            for ferme in etat_fermes: 
                # On cherche le coût minimum et on vérifie que l'état n'est pas déjà fermé
                # peut etre un probleme si le cout de l'etat est inferieur a celui de l'etat fermé si ce sont les memes
                if ouvert[0] < min and ferme[1] != ouvert[1]: 
                    min = ouvert[0]
                    etat_min = ouvert # On récupère l'état minimum, futur etat à developper


        etat_ouverts.remove(etat_min) 
        etat_fermes.append(etat_min)
        etat_dev = etat_min
        etat_fils = []

        fils = np.where(evalH2 == etat_dev[0]+1)

        """print(f"etat_dev = {etat_dev}")"""

        for pos_x, pos_y in zip(fils[0], fils[1]):
            # on verifie toujours qu'il n'y a pas d'obstacle entre la cible et l'etat qu'on developpe
            if cible[0][0] == pos_x and cible[1][0] == pos_y and not(obstacle_H2(etat_dev[1], (pos_x, pos_y), verticaux, horizontaux)): 
                path.append((cible[0][0],cible[1][0])) # On ajoute la cible au path
                path.append(etat_dev[1]) # On ajoute l'état qui, developpé, a trouvé la cible
                etat_tmp = etat_dev[2] # On récupère son état parent
                while True : # il faut reparcourir toute la liste des etats fermes pour retrouver le chemin, car quand on trouve un parent, il faut recommencer la boucle for jusqu'à trouver la cible.
                    for etatf in etat_fermes:
                        if etat_tmp == (position[0][0], position[1][0]): # Si on arrive à la position de départ, on sort grace au break
                            print(f"i = {i}")
                            break
                        elif etatf[1] == etat_tmp: # sinon on cherche l'etat parent dans la liste des etats fermes
                            path.append(etatf[1]) # on ajoute l'etat parent au path
                            etat_tmp = etatf[2] # on récupère le nouvel etat parent
                            # continue 
                    else:
                        continue # On continue la boucle while
                    break # On sort du while grace au break precedent qui amene ici
        
                path.append((position[0][0], position[1][0])) # On ajoute la position de départ en fin de liste
                path.reverse() # On inverse le chemin

                return path, evalCible  # On termine la recherche et on retourne le chemin
            
            if not(obstacle_H2(etat_dev[1], (pos_x, pos_y), verticaux, horizontaux)):
                etat_fils.append((etat_dev[0]+1,(pos_x, pos_y), (etat_dev[1][0], etat_dev[1][1])))
                etat_ouverts.append((etat_dev[0]+1,(pos_x, pos_y), (etat_dev[1][0], etat_dev[1][1])))


        etat_ouvertsTMP = etat_ouverts.copy()
         
        for etatO in etat_ouverts: # On retire les états ouverts qui sont dans les états fermés
            for etatF in etat_fermes:
                if etatO[1] == etatF[1] and any(etat[1] == etatO[1] for etat in etat_ouverts) and etatO in etat_ouverts:
                    etat_ouvertsTMP.remove(etatO)

        # print(f'etat_ouvertsTMP : {etat_ouvertsTMP}')

        etat_ouverts = etat_ouvertsTMP.copy()
        

        """print(f"i = {i}")
        
        print(f"etat_fils = {etat_fils}")
        print(f"etat_ouverts = {etat_ouverts}")
        print(f"etat_fermes = {etat_fermes}")"""


    return [], 0  # Si aucun chemin n'est trouvé


#*******************************TestH2*********************************#

# cellulesTestH2 = [[0, 0, -1, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 1, 0]]

# horizontauxH2 = [[0, 0, 0, 0, 0, 0, 1, 0],
#                   [0, 1, 0, 0, 0, 0, 0, 0],
#                   [1, 0, 0, 0, 0, 0, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 1],
#                   [1, 0, 0, 0, 0, 1, 0, 0],
#                   [0, 0, 0, 0, 0, 0, 0, 1],
#                   [0, 0, 1, 0, 0, 0, 0, 0]]

# verticauxH2 = [[0, 1, 0, 0, 1, 0, 0],
#                 [0, 1, 0, 0, 0, 1, 0],
#                 [0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 1, 0, 0],
#                 [0, 0, 1, 0, 0, 0, 0],
#                 [0, 1, 0, 0, 1, 0, 0]]


# cellulesTestH2_np = np.array(cellulesTestH2)
# verticauxH2_np = np.array(verticauxH2)
# horizontauxH2_np = np.array(horizontauxH2)




# res = evaluation_H2(cellulesTestH2_np, verticauxH2_np, horizontauxH2_np)

# print(f"res = \n {res}")

# path , cout = A_star_h2(cellulesTestH2_np, verticauxH2_np, horizontauxH2_np)

# print(f"path = {path}, cout = {cout}")

# print(obstacle_H2((3,0), (1,0), verticauxH2_np, horizontauxH2_np))

# showgrid(len(cellulesTestH2), cellulesTestH2_np, verticauxH2_np, horizontauxH2_np)


#*******************************TestH1*********************************#

# cellulesTest = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

# cellulesTest_np = np.array(cellulesTest)

# but = np.where(cellulesTest_np == -1)

# print(f"cellulesTest = {cellulesTest_np}")

# verticaux = [[0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0],
#             [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
#             [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
#             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#             [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
#             [0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0],
#             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#             [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
#             [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0],
#             [1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0]]

# horizontaux = [[1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
#                 [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1],
#                 [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
#                 [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1],
#                 [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
#                 [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
#                 [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

# verticaux_np = np.array(verticaux)
# horizontaux_np = np.array(horizontaux)



# print(f"verticaux = {verticaux_np}, horizontaux = {horizontaux_np}")

# chemin, cout = A_star(cellulesTest_np, verticaux_np, horizontaux_np)

# print(f"chemin : {chemin}, cout : {cout}")

# # showgrid(len(cellulesTest_np),cellulesTest_np,verticaux_np,horizontaux_np)

# show_solution(len(cellulesTest_np),cellulesTest_np, verticaux_np, horizontaux_np, chemin)