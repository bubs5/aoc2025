
dialCurrent = 50;
count = 0;

with open('input.txt', 'r') as f:
        for line in f:
                line = line.strip()                
                directionIdentity = line[0] # finds first character
                try:
                        dialNum = line[1:].lstrip() # rest of number
                        numDial = int(dialNum)
                except:
                        print(f"Error in parse")
                        continue

                if directionIdentity == 'L': # left direction casw
                        dialCurrent -= numDial
                        while dialCurrent < 0:
                                dialCurrent += 100
                if directionIdentity == 'R': 
                        dialCurrent += numDial
                        while dialCurrent >= 99:
                                dialCurrent -= 100
                if dialCurrent == 0:
                        count+= 1

        print(f"Password: {count} ")




                        
