import numpy as np
import random
from matplotlib import pyplot as plt
from IPython.display import clear_output
from collections import deque
import time
import heapq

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

def rencontre_obstacle(n, x, y, xt, yt, cellules, murs, direction):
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
    cellules[x][y] = 0
    cellules[xt][yt] = r
    return cellules

def explore_gauche(n, r, x, y, cellules, verticaux, horizontaux, render=False):
    # Exploration gauche
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n, x, y, xt, yt-1, cellules, verticaux, "gauche"):
        
        xt = x
        yt = y-1
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("gauche")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_bas(n, r, x, y, cellules, verticaux, horizontaux, render=False):
    # Exploration bas
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt+1, yt, cellules, horizontaux, "bas"):
        
        xt = x+1
        yt = y
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("bas")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_droite(n, r, x, y, cellules, verticaux, horizontaux, render=False):
    # Exploration droite
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt, yt+1, cellules, verticaux, "droite"):
        
        xt = x
        yt = y+1
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("droite")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_haut(n, r, x, y, cellules, verticaux, horizontaux, render=False):
    # Exploration haut
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt-1, yt, cellules, horizontaux, "haut"):
        
        xt = x-1
        yt = y
        
        cellules = maj_pos(r, x, y, xt, yt, cellules)
        if render:
            clear_output(wait=True)
            showgrid(n,cellules,verticaux,horizontaux)
            print("haut")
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
    queue = deque([(tmp, x, y, cout, path)])
    min_cost = float('inf')
    
    while queue:
        current, x, y, cost, path = queue.popleft() # on récupère le premier élément de la file
        if cost > m or cost >= min_cost: # on arrête si on a dépassé le nombre de mouvements maximum ou si on a déjà trouvé un chemin plus court
            break
        
        if x == butx and y == buty: # on a atteint la cible
            min_cost = min(min_cost, cost) # on met à jour le coût minimum
            if min_cost == cost: # on met à jour le meilleur chemin
                best_path = path
            continue
        
        tmp = np.copy(current)
        
        # Exploration gauche
        xt, yt, fait = explore_gauche(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration bas
        xt, yt, fait = explore_bas(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration droite
        xt, yt, fait = explore_droite(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration haut
        xt, yt, fait = explore_haut(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
    
    if min_cost != float('inf'):
        # on affiche la solution si elle existe
        if render:
            show_solution(n, cellules, verticaux, horizontaux, best_path)
    else:
        print("Pas de solution trouvée pour", m, "mouvements")
    
    return min_cost, best_path

def show_solution(n, cellules, verticaux, horizontaux, path):
    """ Affiche graphiquement la solution trouvée
    """
    tmp = np.copy(cellules)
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
    born_sup, path = recherche_arborescente(m, cellules, verticaux, horizontaux, render=False)
    if born_sup != float('inf'):
        m = born_sup
    n = len(cellules)
    but = np.where(cellules==-1)
    # coordonnées de la cible
    butx = but[0][0]
    buty = but[1][0]
    
    cout = 0
    tmp = np.copy(cellules)
    
    queue = deque()
    min_cost = m
    best_path = {i : [] for i in range(1, k+1)}
    best_path[1] = path
    
    for i in range(2, k+1):
        depart = np.where(cellules == i)
        x = depart[0][0]
        y = depart[1][0]
        path = []
        path.append((x, y))
        queue.append((tmp, i, x, y, cout, path))
    while queue:
        current, r, x, y, cost, path = queue.popleft() # on récupère le premier élément de la file
        if cost > m or cost >= min_cost: # on arrête si on a dépassé le nombre de mouvements maximum ou si on a déjà trouvé un chemin plus court
            break
        #if x == butx and y == buty: # on a atteint la cible
            continue
        if np.isin(-1, current): # on verifie si la cible n'est pas bloquée par un robot
            tmp = np.copy(current)
            cost_bleu, path_bleu = recherche_arborescente(m-cost, tmp, verticaux, horizontaux, render=False)
            cost_all = cost + cost_bleu
            if cost_all < min_cost:
                best_path[r] = path
                min_cost = cost_all
                best_path[1] = path_bleu
        
        tmp = np.copy(current)
        
        # Exploration gauche
        xt, yt, fait = explore_gauche(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, r, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration bas
        xt, yt, fait = explore_bas(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, r, xt, yt, cost+1, path + [(xt, yt)]))
            
        tmp = np.copy(current)
        
        # Exploration droite
        xt, yt, fait = explore_droite(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, r, xt, yt, cost+1, path + [(xt, yt)]))
            
        tmp = np.copy(current)
        
        # Exploration haut
        xt, yt, fait = explore_haut(n, r, x, y, tmp, verticaux, horizontaux)
        if fait:
            queue.append((tmp, r, xt, yt, cost+1, path + [(xt, yt)]))
            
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
    for r in range(k, 0, -1):
        if path[r]:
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

#*******************************Partie 2*********************************

#Question 9

# Avec heuristique h1 on a : 
#- 2 si le robot et la cible ne sont pas sur la meme ligne ou colonne.
#- 1 si le robot et la cible sont sur la meme cible ou colonne.
#- 0 si le robot et la cible sont sur la meme case.

# Définition de la fonction heuristique h1
def h1(position, cible):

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
    
    i=0 # Compteur pour éviter une boucle infinie
    path = [] # Chemin à retourner
    n = len(cellules) 
    m = (n*n)/2 # Nombre max pour pas trop d'itérations (à ajuster si besoin)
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
    x,y,fait = explore_haut(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,fait = explore_bas(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,fait = explore_gauche(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
    copCellules = np.copy(cellules)
    x,y,fait = explore_droite(n, r, position[0][0], position[1][0], copCellules, verticaux, horizontaux)
    etat_fils.append((1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent

    for etat,index in zip(etat_fils, range(len(etat_fils))): # On ajoute les états fils à la liste des états ouverts
        if etat[1] == cible: # Si on a atteint la cible
            path.append((position[0][0], position[1][0]))
            path.append((cible[0][0],cible[1][0]))
            coutG = len(path)-1
            return path, coutG  # On termine la recherche et on retourne le chemin et le cout, ici forcement 2, comme on trouve la cible dans un etat fils de l'etat de depart
        
        etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1], etat[2], etat[3])) # On ajoute le coût de l'heuristique h1
            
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
                    etat_min = ouvert # On récupère l'état minimum, futur etat a developper

        """print(f"min = {min}, etat_min = {etat_min}")"""

        etat_ouverts.remove(etat_min) # On retire l'état minimum de la liste des états ouverts
        etat_fermes.append(etat_min) # On ajoute l'état minimum à la liste des états fermés
        etat_dev = etat_min # On met à jour l'état à développer
        etat_fils = [] # On réinitialise la liste des états fils

        copCellules = majCellules(cellules, etat_dev)
        curr_cellules = etat_dev[3] # On récupère les cellules de l'état à développer
        """print(f"etat_dev = {etat_dev}")"""
        copCellules = majCellules(curr_cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        # On explore les 4 directions possibles qu'on ajoutera à la liste des états fils comme precedemment        
        x,y,fait = explore_haut(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
        copCellules = majCellules(curr_cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,fait = explore_bas(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
        copCellules = majCellules(curr_cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,fait = explore_gauche(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent
        copCellules = majCellules(curr_cellules, etat_dev) # On met à jour les cellules en fonction de l'état développé
        x,y,fait = explore_droite(n, r, etat_dev[1][0], etat_dev[1][1], copCellules, verticaux, horizontaux)
        etat_fils.append((etat_dev[0]+1, (x, y), etat_dev[1], copCellules)) # On ajoute l'état parent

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
            
            etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1], etat[2], etat[3])) # On ajoute le coût de l'heuristique h1 si la cible n'est pas atteinte
            
        
        etats_a_retirer = [] # Liste des états à retirer de la liste des états ouverts
        for etatO in etat_ouverts: # On retire les états ouverts qui sont dans les états fermés
            for etatF in etat_fermes:
                if etatO[1] == etatF[1]:
                    etats_a_retirer.append(etatO)
                    break
        
        for etatR in etats_a_retirer: # On retire les états de la liste des états ouverts
            etat_ouverts.remove(etatR)
        
                    
                    
        """print(f"etat_ouverts = {etat_ouverts}")"""

        i+=1
        

    print(f"i = {i}")

    return [], 0  # Si aucun chemin n'est trouvé


#*******************************Test*********************************#

# cellulesTest = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, -1, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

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


# print(f"chemin : {A_star(cellulesTest_np, verticaux_np, horizontaux_np)[0]}, cout : {A_star(cellulesTest_np, verticaux_np, horizontaux_np)[1]}")

# showgrid(12,cellulesTest_np,verticaux_np,horizontaux_np)