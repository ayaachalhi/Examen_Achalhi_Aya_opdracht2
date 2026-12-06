import shutil #is om bestanden en mappen te kopieren, verplaatsen, verwijderen of archieveren
import os
from datetime import datetime

bronfolder = input("Geef het bronfolder,waar bestanden zijn opgeslagen: ")
bestemingfolder = input("naar waar moet deze verstuurd worden: ")

os.makedirs(bestemingfolder)     #directory aanmaken

shutil.copytree(bronfolder, bestemingfolder)    #bestanden van bronfolder word naar bestemingfolder gekopieerd

print("Back-up succesvol uitgevoerd!")

nu = datetime.now()

with open("logbestand.txt", "a") as log:   #logbestand aangemaakt waar elke log word toegevoegd
    log.write(f"{nu} - Backup uitgevoerd van {bronfolder} naar {bestemingfolder}\n")