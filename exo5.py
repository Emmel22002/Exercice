distance = [150, 230, 310, 80]
distance_totale = sum(distance)

carburant  = (distance_totale * 8)/100
budget = carburant * 1.90
pause = distance_totale/400

print("Distance totale : {} km".format(distance_totale))
print("Budget carburant : {} €".format(budget))
print("Pauses : {} pause(atteinte à 400 km)".format(pause))