# --- Budget mensuel interactif ---

print("=== Calculateur de budget mensuel ===")

# Entrée du revenu
revenu = float(input("Entrez votre revenu mensuel ($) : "))

# Entrée des dépenses
print("\n--- Entrez vos dépenses ---")
loyer = float(input("Loyer : "))
transport = float(input("Transport : "))
telephone = float(input("Téléphone : "))
nourriture = float(input("Nourriture : "))
divertissement = float(input("Divertissement : "))

# Calcul total des dépenses
total_depenses = (
    loyer + transport + telephone + nourriture + divertissement
)

# Calcul du solde restant
solde = revenu - total_depenses

# Affichage des résultats
print("\n=== Résumé du budget ===")
print(f"Revenu mensuel : {revenu:.2f} $")
print(f"Total des dépenses : {total_depenses:.2f} $")
print(f"Solde restant : {solde:.2f} $")

# Résumé à afficher
resume = f"""
=== Résumé du budget mensuel ===
Revenu : {revenu:.2f} $
Total des dépenses : {total_depenses:.2f} $
Solde restant : {solde:.2f} $

Détails :
- Loyer : {loyer:.2f} $
- Transport : {transport:.2f} $
- Téléphone : {telephone:.2f} $
- Nourriture : {nourriture:.2f} $
- Divertissement : {divertissement:.2f} $
"""

print(resume)

# Analyse simple
if solde > 0:
    print("✅ Félicitations ! Vous avez un excédent ce mois-ci.")
elif solde == 0:
    print("😐 Votre budget est parfaitement équilibré.")
else:
    print("⚠️ Attention, vous dépensez plus que votre revenu !")

# --- Sauvegarde dans un fichier texte ---
nom_fichier = input("\nEntrez le nom du fichier de sauvegarde (ex: budget_octobre.txt) : ")

# Écriture dans le fichier
with open(nom_fichier, "w", encoding="utf-8") as fichier:
    fichier.write(resume)

print(f"\n💾 Résumé enregistré avec succès dans le fichier : {nom_fichier}")