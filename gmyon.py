def elave():

    work = input("hansi hereket-")

    while True:
        try:
            gmyset = int(input("nece set-"))
            if not 0 <= gmyset <= 10:
                raise ValueError("set sayi 1 ile 10 arasinda olmalidir")
            break
        except ValueError as e:
            print(f"xeta: {e}") 

    while True:
        try:
            reps = int(input("nece reps-"))
            if not 0 <= reps <= 10:
                raise ValueError("set sayi 1 ile 10 arasinda olmalidir")
            break
        except ValueError as e:
            print(f"xeta: {e}") 

    while True:
        try:
            kg = input("kg-")
            break
        except ValueError:
            print("eded daxil edin")
            
    with open ("notegmyi.txt" , "a") as f:
        f.write(f"{work}-{gmyset} x {reps} x {kg}\n")
