# Questions

## Question 1

la representation des états comporte 3 matrices :

- 1 matrice de taille $n*n$ representant les places des k robots

- L'etat final est l'état où la cible et le robot sont sur la meme case dans la matrice
  
## Question 2

- k robots
- $n^2$ cases

- pour 1 robot on a :
$$n^2 solutions$$
- pour 2 robots on a :
$$(n^2) * (n^2-1)$$
- donc pour $k$ robots on a :
$$\prod_{i=0}^{k-1} (n^2 - i)$$

## Question 3

- $5^k  - 1$

  - 5 : gauche droite haut bas et ne rien faire
  - k : nombre de robots
  - -1: etat simmilaire a l'etat d'avant

## Question 4

- choix : recherche en largeur
