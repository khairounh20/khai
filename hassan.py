import random

# Komputer inacagua namba ya siri kati ya 1 na 10
namba_ya_siri = random.randint(1,10)
jaribio = 0

print("---KARIBU KWENYE MCHEZO WA KUKISIA NAMBA!---")
print("Nimepata namba kati ya 1 na 10. Je, unaweza kuipata?")

while True:
    #Mtoto anaingiza namba yake 
    kisia =int(input("\nAndika namba yako:"))
    jaribio += 1 #Tunahesabu amewezesha mara ngapi?

    if kisia < namba_ya_siri:
        print("Imepungua Jaribu namba ndogo kidogo.")
    else:
        print(f"HONGERA! Umepata namba {namba_ya_siri} kwa majaribio {jaribio}.")
        break # Hapa mchezounaishiabaada ya kupata jibu sahihi
    
