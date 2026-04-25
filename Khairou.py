print("---KARIBU KWENYE CHEMSHA BONGO YA KHAIROUN!---")
jina = input("Ingiza jina lako:")
print(f"Habari {jina} tuanze mchezo wetu!\n")

alama = 0

# Swali la 1
jibu1 = input("1.Ni mnyama gani mrefukuliko wote duniani?").lower()
if jibu1 == "twiga":
    print("sahihi!.✅")
    alama += 1
else:
    print("Umekosea! Jibu ni twiga.❌")  

# Swali la 2
jibu2 =input("2. Rangi ya bendera ya Tanzania yenye asili ya madini ni ipi?").lower()
if jibu2 == "dhahabu" or jibu2 == "njano":
    print("Sahihi!.✅")
    alama += 1

else:
    print("umekosea! Jibu ni dhahabu/njano.❌")

# Swali la 3 
jibu3 =input("3. Python ni jina la lugha ya programu na pia ni jina la nini?").lower()
if jibu3 == "nyoka":
    print("Sahihi!.✅")
    alama += 1
else:
    print("Umekosea! Jibu ni Nyoka.❌")    

#Matokeo ya mwisho
print(f"\nMchezo umeisha,{jina}!")
print(f"Umepata alama {alama} kati ya 3.")  

if alama == 3:
    print("Honera sana! Wewe ni genius!🌟")
elif alama >= 1:
    print("Jaribio zuri!Unaez ufanya vizur zaidi!.👍")
else:
    print("Usikate tamaa,jaribu tena kusoma!.📚") 





