print((5 * (((25 % 13) + 13) + 100) / (2 + 13)) // 2)

var = 1
print(var)
var = var + 1
print(var)

# Pitàgoras theorem
a = 3
b = 4
c = (a**2 + b**2) ** 0.5
print("c =", c)

#Pomes
marc = 3
ash = 5
mi = 6
print(marc, ash, mi, sep=", ")
total_pomes = marc + ash + mi
print("Nombre total de pomes:", total_pomes)

x = x * 2
sheep = sheep + 1
x *= 2 #Same as x = x * 2
sheep += 1 #Same as sheep = sheep + 1

#Conversor milles to kilometers
kilometers = 12.25
miles = 7.38
miles_to_kilometers = miles * 1.609344
kilometers_to_miles = kilometers / 1.609344
print(miles, "milles són", round(miles_to_kilometers, 2), "kilometres") #round() rounds the number to the nearest integer or to the specified number of decimal places
print(kilometers, "kilometres són", round(kilometers_to_miles, 2), "milles")