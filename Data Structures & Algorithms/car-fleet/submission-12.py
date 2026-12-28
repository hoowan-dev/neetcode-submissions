class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed)) # bind positions and speeds together
        cars = sorted(cars, key = lambda x : x[0], reverse=True)

        finishTimes = [(target - cars[0][0]) / cars[0][1]]
        for i in range(1, len(cars)):
            car = cars[i]
            finishTime = (target - car[0]) / car[1]
            
            if finishTime > finishTimes[-1]:
                finishTimes.append(finishTime)

        return len(finishTimes)