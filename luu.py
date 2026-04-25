print(" -----KIKOKOTOZI CHA NAMBA----")
while True:
    ingiza_no = input("ingiza no hapa (au 'acha' kuandika)")
    if ingiza_no.lower() == 'acha':
        print("Ahsante kwa kutumia mfumowet. Kazi njema")
        break
    namba =int(ingiza_no)

    if namba %2 == 0:
        print(f"namba {namba} ni SHUFWA: ")
    else:
        print(f"namba {namba} ni TASA: ")    
