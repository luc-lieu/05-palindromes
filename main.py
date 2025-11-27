"""
    Exercice 05-palindromes
"""

#### Fonction secondaire

def ispalindrome(p: str) -> bool:
    """Vérifier si la chaîne donnée est un palidrome.
    Args:
        p (str): Chaîne à vérifier.
    Returns:
        bool: Valeur de vérité de la proposition "p est un palindrome"
    """

    # Mettre en minuscules, désaccentuation de la chaîne, enlever la ponctuation
    p = p.lower()
    p = p.translate(str.maketrans("éèêeëàâäîïôöùûüç", "eeeeeaaaiioouuuc"))
    p = p.replace(" ", "").replace(",", "").replace("-", "").replace("!", "")
    p = p.replace("?", "").replace("'", "").replace(":", "")

    # Evaluer la valeur de vérité ispalindrome(p)
    if len(p)==0 or len(p)==1:
        return True
    if p[0]==p[-1]:
        return ispalindrome(p[1:-1])
    return False

#### Fonction principale


def main():
    """
        Fonction principale qui affiche les mots d'une liste
          avec la valeur de vérité de "le mot est un palindrome"
    """
    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie", "111"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
