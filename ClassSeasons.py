class Seasons:
    def __init__(self, weather, temperature, time):
        self.weather = weather
        self.temperature = temperature
        self.timeOfYear = time

    def describe_season(self):
        return f"The weather is {self.weather} and the temperature is {self.temperature}°F."

    def get_timeOfYear(self):
        return f"This season is in {self.timeOfYear}."  
    
def seasonTime(season: Seasons):
    return season.get_timeOfYear()

print("This is the Seasons class")

winter = Seasons("snowy", -2, "winter")
summer = Seasons("Sunny", 87, "summer")
spring = Seasons("Rainy", 57, "spring")
fall = Seasons("Cool", 45, "fall")

print(winter.describe_season())
print(seasonTime(winter))

print(summer.describe_season())
print(seasonTime(summer))   

print(spring.describe_season())
print(seasonTime(spring))

print(fall.describe_season())
print(seasonTime(fall)) 