print("Welcome to guess animal")
list_Animals = {
    "Cat": {
        "Color": ["White", "Black", "Silver", "Cream", "Brown"],
        "Size": {
            "Length": "23-25 cm",
            "Height": "23-30 cm"
        },
        "Type": "Mammal",
        "Lifespan": "12-15 years",
        "Habitat": "Urban areas"
    },
    "Dog": {
        "Color": ["Yellow", "Brown", "Black", "White", "Black and Brown"],
        "Size": {
            "Length": "30-90 cm",
            "Height": "25-80 cm"
        },
        "Type": "Mammal",
        "Lifespan": "10-12 years",
        "Habitat": "Urban areas"
    },
    "Crocodile": {
        "Color": "Dark Green",
        "Size": {
            "Length": "3-5 m",
            "Height": "1-1.5 m"
        },
        "Type": "Reptile",
        "Lifespan": "70-100 years",
        "Habitat": "Freshwater areas"
    },
    "Eagle": {
        "Color": "Brown",
        "Size": {
            "Length": "70-90 cm",
            "Height": "60-75 cm"
        },
        "Type": "Bird",
        "Lifespan": "20-30 years",
        "Habitat": "Mountains and forests"
    },
    "Elephant": {
        "Color": "Gray",
        "Size": {
            "Length": "6-7.5 m",
            "Height": "2.5-4 m"
        },
        "Type": "Mammal",
        "Lifespan": "60-70 years",
        "Habitat": "Forests and grasslands"
    },
    "Snake": {
        "Color": "Green and Brown",
        "Size": {
            "Length": "1-3 m",
            "Height": "10-15 cm"
        },
        "Type": "Reptile",
        "Lifespan": "10-20 years",
        "Habitat": "Forests and deserts"
    },
    "Rabbit": {
        "Color": ["White", "Gray", "Brown", "Black"],
        "Size": {
            "Length": "30-50 cm",
            "Height": "25-30 cm"
        },
        "Type": "Mammal",
        "Lifespan": "8-12 years",
        "Habitat": "Grasslands and forests"
    },
    "Turtle": {
        "Color": "Green and Brown",
        "Size": {
            "Length": "20-60 cm",
            "Height": "10-20 cm"
        },
        "Type": "Reptile",
        "Lifespan": "50-100 years",
        "Habitat": "Freshwater and coastal areas"
    },
    "Parrot": {
        "Color": ["Green", "Blue", "Yellow", "Red"],
        "Size": {
            "Length": "25-40 cm",
            "Height": "20-30 cm"
        },
        "Type": "Bird",
        "Lifespan": "20-30 years",
        "Habitat": "Tropical and subtropical forests"
    },
    "Horse": {
        "Color": ["Brown", "Black", "White", "Gray"],
        "Size": {
            "Length": "2.5-3 m",
            "Height": "1.4-1.8 m"
        },
        "Type": "Mammal",
        "Lifespan": "25-30 years",
        "Habitat": "Grasslands and farms"
    },
    "Frog": {
        "Color": ["Green", "Brown", "Yellow"],
        "Size": {
            "Length": "5-15 cm",
            "Height": "5-10 cm"
        },
        "Type": "Amphibian",
        "Lifespan": "5-10 years",
        "Habitat": "Wetlands and forests"
    },
    "Goldfish": {
        "Color": "Orange and Gold",
        "Size": {
            "Length": "5-15 cm",
            "Height": "5-10 cm"
        },
        "Type": "Fish",
        "Lifespan": "10-15 years",
        "Habitat": "Freshwater aquariums and ponds"
    },
        "Lion": {
        "Color": ["Tan", "Brown"],
        "Size": {
            "Length": "1.4-2.5 m",
            "Height": "1.2-1.5 m"
        },
        "Type": "Mammal",
        "Lifespan": "10-14 years",
        "Habitat": "Savannas and grasslands"
    },
    "Giraffe": {
        "Color": ["Yellow", "Brown"],
        "Size": {
            "Length": "4.3-5.7 m",
            "Height": "4.5-6 m"
        },
        "Type": "Mammal",
        "Lifespan": "25-30 years",
        "Habitat": "Savannas and open woodlands"
    },
    "Penguin": {
        "Color": ["Black", "White"],
        "Size": {
            "Length": "60-90 cm",
            "Height": "40-50 cm"
        },
        "Type": "Bird",
        "Lifespan": "15-20 years",
        "Habitat": "Antarctic and sub-Antarctic regions"
    },
    "Kangaroo": {
        "Color": ["Gray", "Brown"],
        "Size": {
            "Length": "0.8-2.0 m",
            "Height": "1-1.8 m"
        },
        "Type": "Mammal",
        "Lifespan": "8-12 years",
        "Habitat": "Grasslands and forests"
    },
    "Dolphin": {
        "Color": ["Gray", "Blue"],
        "Size": {
            "Length": "2-4 m",
            "Height": "1-1.5 m"
        },
        "Type": "Mammal",
        "Lifespan": "20-60 years",
        "Habitat": "Oceans and seas"
    },
    "Octopus": {
        "Color": ["Red", "Brown", "Blue"],
        "Size": {
            "Length": "0.3-5 m",
            "Height": "Variable"
        },
        "Type": "Mollusk",
        "Lifespan": "1-5 years",
        "Habitat": "Oceans and seas"
    },
        "Panda": {
        "Color": ["Black", "White"],
        "Size": {
            "Length": "1.2-1.9 m",
            "Height": "60-90 cm"
        },
        "Type": "Mammal",
        "Lifespan": "20-30 years",
        "Habitat": "Bamboo forests in China"
    },
    "Hedgehog": {
        "Color": ["Brown", "Gray"],
        "Size": {
            "Length": "20-30 cm",
            "Height": "10-15 cm"
        },
        "Type": "Mammal",
        "Lifespan": "3-7 years",
        "Habitat": "Gardens and forests"
    },
    "Sloth": {
        "Color": ["Brown", "Green"],
        "Size": {
            "Length": "60-80 cm",
            "Height": "50-70 cm"
        },
        "Type": "Mammal",
        "Lifespan": "20-30 years",
        "Habitat": "Tropical rainforests"
    },
    "Chameleon": {
        "Color": ["Green", "Brown", "Blue", "Yellow"],
        "Size": {
            "Length": "15-60 cm",
            "Height": "5-10 cm"
        },
        "Type": "Reptile",
        "Lifespan": "5-10 years",
        "Habitat": "Forests and deserts"
    },
    "Bison": {
        "Color": ["Brown", "Black"],
        "Size": {
            "Length": "2.5-3.5 m",
            "Height": "1.5-2 m"
        },
        "Type": "Mammal",
        "Lifespan": "15-20 years",
        "Habitat": "Grasslands and plains"
    },
    "Armadillo": {
        "Color": ["Gray", "Brown"],
        "Size": {
            "Length": "40-100 cm",
            "Height": "15-25 cm"
        },
        "Type": "Mammal",
        "Lifespan": "4-7 years",
        "Habitat": "Grasslands and forests"
    }
}
def random_Animal():
    import random
    all_Name_Animals = list(list_Animals.keys())
    confirmed_Random_Animal = random.choice(all_Name_Animals)
    return confirmed_Random_Animal

def answers_Value(check_Name, value_Name):
    animal_Value = list_Animals[check_Name][value_Name]
    if type(animal_Value) == list:
        for i in animal_Value:
            print(f'{value_Name} is {i}')
    elif type(animal_Value) == dict:
        for i in animal_Value.values():
            print(f'{value_Name} is {i}')
    else:
        print(f'{value_Name} is {animal_Value}')

random_Animal_Name = random_Animal()
# print(random_Animal_Name)
Run = 6
print("Ask a question about the animal or guess the animal's name")
while Run > 0:
    print(f'number of remaining opportunities {Run}')
    Run -= 1
    guess_Animal = input("guess or question : ")
    if random_Animal_Name in guess_Animal.title():
        print("You Win")
        break
    elif "color" in guess_Animal or "Color" in guess_Animal:
        answers_Value(random_Animal_Name, "Color")
        continue
    elif "size" in guess_Animal or "Size" in guess_Animal:
        answers_Value(random_Animal_Name, "Size")
        continue
    elif "type" in guess_Animal or "Type" in guess_Animal:
        answers_Value(random_Animal_Name, "Type")
        continue
    elif "lifespan" in guess_Animal or "Lifespan" in guess_Animal:
        answers_Value(random_Animal_Name, "Lifespan")
        continue
    elif "habitat" in guess_Animal or "Habitat" in guess_Animal:
        answers_Value(random_Animal_Name, "Habitat")
        continue
    else:
        print("Your guess animal name or question is wrong")
        Run += 1