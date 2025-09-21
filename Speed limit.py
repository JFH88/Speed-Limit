while True:
    numberOfData = int(input())
    if numberOfData == -1:
        break
    elif numberOfData != -1:
        speed = []
        time = [0]
        
        for i in range(numberOfData):
            newSpeed, newTime = input().split()
            newSpeed = int(newSpeed)
            newTime = int(newTime)

            speed.append(newSpeed)
            time.append(newTime)

        time = [(time[i] - time[i-1]) for i in range(1, numberOfData+1)]
        print(sum([(time[i] * speed[i]) for i in range(numberOfData)]), "miles")