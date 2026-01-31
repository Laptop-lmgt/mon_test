import math
import time
import os

# Paramètres d'affichage pour Acer
LARGEUR = 70
HAUTEUR = 25
SYMBOLES = " .:-=+*#%@" # Dégradé de densité

def generer_vague(t):
    ecran = []
    for y in range(HAUTEUR):
        ligne = ""
        for x in range(LARGEUR):
            # Calcul de la "profondeur" et de l'onde
            # On utilise le sinus et le cosinus pour l'animation
            d = math.sqrt((x - LARGEUR/2)**2 + (y - HAUTEUR/2)**2)
            z = math.sin(d * 0.3 - t)
            
            # Transformation de la valeur -1/1 en index pour les symboles
            idx = int((z + 1) / 2 * (len(SYMBOLES) - 1))
            ligne += SYMBOLES[idx]
        ecran.append(ligne)
    return ecran

def main():
    t = 0
    try:
        while True:
            # Nettoyage rapide du terminal Linux
            print("\033[H", end="") 
            vague = generer_vague(t)
            for ligne in vague:
                # Ajout de couleur bleue pour l'aspect visuel
                print(f"\033[34m{ligne}\033[0m")
            
            t += 0.2
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nAnimation stoppée !")

if __name__ == "__main__":
    main()