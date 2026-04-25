kadi_namba = "*149*01#"
pin_sahihi = "1234"

while True:
    pini = input("ingiza pini namba: ")

    if pini == pin_sahihi:
        print("karibu kwenye KHAIROUN MONEY")
        break
    else:
            print("Invalid PIN connection. Try again")
            print("-----------------")
menu = ["1.Marhaba ZANZIBAR","2.Internet","3.Dakika and sms","4.Royal&Combo"]

for i in menu:
    print(i)

chaguo = input("chagua namba ya huduma")

if chaguo == "1":
    print("umechagua Marhaba ZANZIBAR.Furahia ofa za vifurushi")

elif chaguo == "2":
    print("umechagua internet.Nnnua bando la data sasa")
    vifurushi = ["1.Sh 2,000(GB 1 -Siku 1)", "2. Siku 7","3. Wiki 1","4. Mwenzi 1","5.5G"]

    for v in vifurushi:
        print (v)

    kifurushi_chaguo = input("Tafadhali chagua vifurushi:")

    if kifurushi_chaguo == "1":
        print("kujiunga kifurushi cha wiki")
        lipa =["1. lipa kwa salio la kawaida","2. salio la Halopesa"]

        for l in lipa:
            print(l)

        lipa_bill = input("Chagua njia ya kulipa huduma:")

        if lipa_bill == "1":
            print("Hongera sana umechagua lipa kwa salio la kawaida")
            siri = input("Tafadhali weka namba ya siri:")

        if siri == pin_sahihi:
            print("Hongera umefanikiwa kujiungakifurushi cha siku 10 GB 1")
        else:
                print("Namba ya siri siyo sahihi. Muamala umeshindikana.")

elif chaguo =="3":
    print("Umechagua Dakika & SMS. Angalia ofa zako hapa.")

elif chaguo =="4":
    print("Umechagua Royal & Combo. Furahia huduma bora.")

else:
        print("Chaguo lako siyo sahihi. Jaribu tena.")
        




