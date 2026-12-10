print("Hello duniya")

#list creation
# somethingn in [] big brackets its list 

games=["gtav","valorant","mariyo","godofwar","dave"]
print(games[0])

print("--------------------------------------")
games.append("clashroyal")
print(games[-1])

print("--------------------------------------")
#removing items by name it uses .remove form list

games.remove("godofwar")
print(games)

print("--------------------------------------")
 #counting items in a list

count=len(games)
print (f"length of games is{count}")

#adding item in infron of the list 
game1="subway"
games.insert(0,game1)
print(games)

print("--------------------------------------")
print


#USING pop in list

x=games.pop(0)
print(f"we removed 0th index form the list now the list is = {games}")
print(f"{x}was the game remmoved from the list")
print("")
print("--------------------------------------")


#using of tupil

veggis=("aluuu","gobi","tarkari",1,1.23242)
voklagyo= veggis * 2
print(voklagyo)
print(veggis[0])


# zz=print("")print("")print("--------------------------------------")
# print("sdasdasdasd")
# zz
# print("sdasdadasdasdasdasd")
# zz=print("--------------------------------------")
# print("")
# print("")
# print("sdasdasdasd")
# zz

# print("sdasdasdasd")


print("")
print("")
print("--------------------------------------")

#dictionary

student = {
    "name":"kale",
    "age":23,
    "course":"origami"
}
print("")
print("")
print("--------------------------------------")



#accessing the value from its key

print(student["name"])

#using get in dictionary .get="used when to throw an exeption for example lookbelow "
email=student.get("email","xaina ta email")
print(email)

print("")
print("")
print("--------------------------------------")


#addding new key variable in the dictionart 
student["grade"]="A"
student["age"]=23
print(student)



print("")
print("")
print("--------------------------------------")


#now using sets 
new={"sdas","sdada","sdadasda"}
new.add("ulala")
new.remove("ulala")
new.pop()
print(new)

print("")
print("")
print("--------------------------------------")

##classrooom hands on assesment

#make a list (1)

new1=["milk","bread","eggs"]
new1.append("butter")
print(new1)

#remove bread from the list

new1.remove("bread")
print(new1)

#identefing the total number in the list

x=len(new1)
print(f"its length is = {x}")


#make tupil and replacing(2)
# office_location=("kathmandu",44600)
# print(office_location[0])
# office_location[1]=44666
# print(office_location)

#making dictionary and adding the given values (3)

student_scores={
    "Ram":85,
    "Sita":92,
    "Gita":78
}

print(student_scores)

#trying to print hari when there is no key hari in the given dictionary so using .get to throw the exception

x=student_scores.get("hari","hari is not found in the given dictionary")
print(x)


#adding new data in dictionary

student_scores["hari"]=67
print(student_scores)

student_scores.update({"wazza":56})
print(student_scores)

#sets (4)

listtt=["utmtubsabur@gmia.com","whattheheli@gmail.com","nihowma@gmail.com","utmtubsabur@gmia.com"]
set(listtt)
print(set(listtt)) 








































