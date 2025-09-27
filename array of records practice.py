#Haroon Ansar

def fillarrayofrecords():
    #set up record structure
    from dataclasses import dataclass
 
    @dataclass 
    class eachcity:
        city: str
        country: str
        population: float
        language: str
 
    # set up an array of records
    lotsofcities=[eachcity ("", "", 0.0, "") for i in range (3)]
 
    lotsofcities[0].city="Glasgow"
    lotsofcities[0].country="Scotland"
    lotsofcities[0].population=0.5
    lotsofcities[0].language="English"
    lotsofcities[1].city="Faro"
    lotsofcities[1].country="Portugal"
    lotsofcities[1].population=1.0
    lotsofcities[1].language="Portugese"
    lotsofcities[2].city="Edinburgh"
    lotsofcities[2].country="Scotland"
    lotsofcities[2].population=0.4
    lotsofcities[2].language="English"
    return lotsofcities
 
#main
allcities = fillarrayofrecords()
searchValue = int(input("enter a number from 0 to 2 "))

#fetch from the array of records
for i in range(len(allcities)):
    if searchValue == i:
        print(allcities[i].city)
        print(allcities[i].country)
        print(allcities[i].population)
        print(allcities[i].language)
        
