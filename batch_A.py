import json
import requests

players = ["Jannik Sinner", "Carlos Alcaraz", "Novak Djokovic", "Alexander Zverev", "Daniil Medvedev", "Alex De Minaur", "Felix Auger Aliassime", "Taylor Fritz", "Lorenzo Musetti", "Arthur Fils", "Ben Shelton", "Learner Tien", "Alexander Bublik", "Jiri Lehecka", "Jack Draper", "Jakub Mensik", "Sebastian Korda", "Casper Ruud", "Joao Fonseca", "Tommy Paul", "Francisco Cerundolo", "Alejandro Davidovich Fokina", "Andrey Rublev", "Frances Tiafoe", "Alex Michelsen", "Valentin Vacherot", "Ugo Humbert", "Stefanos Tsitsipas", "Tallon Griekspoor", "Karen Khachanov", "Cameron Norrie", "Tomas Machac", "Raphael Collignon", "Tomas Martin Etcheverry"]

urls = []
for name in players:
    clean = name.replace(" ", "")
    urls.extend([f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqq", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqr1", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqw1"])

payload = {"urls": urls, "formats": ["html"], "waitFor": 15000}
res = requests.post("http://localhost:3002/v1/batch/scrape", json=payload)
print(f"🚀 Batch A Sent! ID: {res.json().get('id')}")
