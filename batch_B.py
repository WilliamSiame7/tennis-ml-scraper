import requests
players = ["Flavio Cobolli", "Matteo Berrettini", "Corentin Moutet", "Ethan Quinn", "Brandon Nakashima", "Rafael Jodar", "Denis Shapovalov", "Gael Monfils", "Jaume Munar", "Marin Cilic", "Arthur Rinderknech", "Alejandro Tabilo", "Yibing Wu", "Eliot Spizzirri", "Grigor Dimitrov", "Luciano Darderi", "Reilly Opelka", "Marcos Giron", "Zizou Bergs", "Arthur Cazaux", "Marton Fucsovics", "Fabian Marozsan", "Hamad Medjedovic", "Yannick Hanfmann", "Holger Rune", "Jenson Brooksby", "Hubert Hurkacz", "Lorenzo Sonego", "Gabriel Diallo", "Jordan Thompson", "Sebastian Baez", "Kamil Majchrzak", "Pablo Carreno Busta"]
urls = []
for name in players:
    clean = name.replace(" ", "")
    urls.extend([f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqq", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqr1", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqw1"])
payload = {"urls": urls, "formats": ["html"], "waitFor": 15000}
res = requests.post("http://localhost:3002/v1/batch/scrape", json=payload)
print(f"🚀 Batch B Sent! ID: {res.json().get('id')}")
