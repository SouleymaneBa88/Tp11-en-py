#creer un fichier note.txt
with open('note.txt','w') as f:
    f.write("Bonsoir je me nomme souleymane \n")
    f.write("je suis apprenant a simplon \n")
    f.write("actuellement j'apprends python\n")

# ce bout de code permet de lire le fichier note.txt de l'afficher
with open('note.txt', 'r',encoding= 'utf-8') as f:
    contenu = f.read()
    print(contenu)

# Ajouter une nouvelle ligne
text_ajouter = 'Je reve de devenir developpeur full stack'
with open('note.txt', 'a',encoding= 'utf-8') as f:
         f.write('\n')
         f.write(text_ajouter)

#supprimer la dernier ligne
mon_fichier = 'note.txt'
with open(mon_fichier, 'r',encoding= 'utf-8') as f:
    ligne = f.readlines()
    del ligne[-1]
#reecrit le contenu avec les lignes restants
with open(mon_fichier,'w',encoding='utf-8') as f:
    f.writelines(ligne)
    print(f"la derniere ligne a ete supprime {mon_fichier}")

#Gerer le cas ou le fichier n'existe pas
try:
    with open('note1.txt', 'r') as f:
        contenu = f.read()
        print("fichier existe et lu avec success")
except FileNotFoundError:
    print("Erreur! le fichier n'existe pas")
#===============================================================================================================

# Parti 2

import json
dict_representant = {
    'nom':"ba",
    'prenom':"souleymane",
    'matricule':123456
}
#Sauvegarder le dict dans le json et le creer automatiquement le fichier json
with open('data.json', 'w',encoding='utf-8') as fichier_json:
    json.dump(dict_representant,fichier_json, indent=4)
    print("Dictionnaire bien sauvegarder dans le fichier data.json")

#Afficher les donnees du json
with open('data.json', 'r', encoding='utf-8') as fichier_json:
    donnees_json = json.load(fichier_json)
    print(f"voici les donnees dans le fichiers json {donnees_json}")

#modifier la valeur du matricule
donnees_json['matricule'] = 8830256
print(donnees_json)

# Non la modification ne sera pas conserve dans le json
#===============================================================================================================

# Parti 3

import json
import os
score = {
  'compteur':0
 }
fichier1 = 'data3.json'
# sauvegarder le compteur dans le fichier
def sauvegarde_compteur(score):
  try:
    with open(fichier1, 'w') as f:
      json.dump(score, f, indent=4)
      print(f"compteur sauvegardé dans {fichier1}")
  except Exception as e:
    print(f"Erreur lors de la sauvegarde: {e}")

#creer le fichier json
with open(fichier1,'w',encoding='utf-8') as fichier:
  json.dump(score,fichier, indent= 4)
try:
  if os.path.exists(fichier1) :
    with open('data3.json','r', encoding='utf-8') as f:
      score['compteur'] += 1
      print(f"le fichier existe et le compteur est egale a {score}")
  else:
    with open('data3.json','r', encoding='utf-8') as f:
      print(f"le fichier est cree et le compteur par defaut est egale a {score}")
except FileNotFoundError:
  print("Erreur! fichier n'existe pas")
# augmenter le compteur
def augmenter():
  with open('data3.json', 'r') as fichier:
    print(score)
    # if choix == 1:
    score['compteur'] += 1
    sauvegarde_compteur(score)
    print(f"le compteur augmente {score}")
# diminuer le compteur
def diminuer():
    # if choix == 2:
      score['compteur'] -= 1
      print(score)
# si le fichier existe
try:
  fichier_inexistant = 'datas.json'
  with open(fichier_inexistant,'r') as f:
    contenu = f.read()
except FileNotFoundError:
      print(f"Le fichier {fichier_inexistant} est inexistant")
# verifier si le fichier est vide
try:
  fichier_vide = 'data1.json'
  with open('data1.json', 'w+') as f:
    contenu = f.read()
    if not contenu :
      print(f"Le fichier  {fichier_vide}  est vide")
    else:
      print("traitement du fichier")
except FileNotFoundError:
  print(f" Erreur! {fichier_vide} fichier non trouvee")


while True:
  print("\n Choix un option entre 1 et 2 pour modifier le compteur")
  print("1. augumenter")
  print("2. diminuer")
  try:
    choix = int(input(" Choisis un option : "))
    if choix == 1:
      augmenter()
      break
    elif choix == 2:
      diminuer()
      break
  except Exception :
    print
