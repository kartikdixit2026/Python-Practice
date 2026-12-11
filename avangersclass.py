class avanger:

    avangers=[]
    
    def __init__(self,name,superpower,rank):
        self.name=name
        self.superpower=superpower
        self.rank=rank
        avanger.avangers.append(self.name)

    def info(self):
        print(f"avanger: {self.name}, supeerpower: {self.superpower}, rank: {self.rank}")


class power(avanger):

    powerusers=[]
    def __init__(self,name,superpower,rank):
        super().__init__(name,superpower,rank)
        power.powerusers.append(self.name)
        

class skill(avanger):

    skillusers=[]
    def __init__(self,name,superpower,rank):
        super().__init__(name,superpower,rank)
        skill.skillusers.append(self.name)
        


ironman=avanger("Tony stark","high tech titanium suit", 3)
hulk=power("bruce banner","raw muscle power when angry",4)
captain_america=skill("steve rogers","honor and no fear of death",1)
thor=power("thor odinson","thunder",2)

ironman.info()
thor.info()
captain_america.info()
hulk.info()

print(power.powerusers)
print(avanger.avangers)
print(skill.skillusers)




    