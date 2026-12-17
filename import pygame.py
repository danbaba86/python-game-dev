import pygame

pygame.init()
marks = {
    "math": "100%",
    "science": "70%",
    "english": "90%",
    "history": "60%"
}
print("math:",marks["math"])
print("science:",marks["science"])
print("english",marks["english"])
print("history",marks["history"])

marks["arts and crafts"] = "80%"
marks["reeding"] = "50%"

print("arts and crafts:",marks["arts and crafts"])
print("reeding:",marks["reeding"])

del marks["reeding"]

print("Keys:", marks.keys())
print("Values:", marks.values())
print("Items:",marks.items())
print("reeding" in marks)
print("arts and crafts" in marks)

for key,value in marks.items():
    print(key,":",value)

pygame.quit()