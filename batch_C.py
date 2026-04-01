import requests
players = ["Zachary Svajda", "Roberto Bautista Agut", "Alexander Blockx", "Botic Van De Zandschulp", "Dino Prizmic", "Benjamin Bonzi", "Juncheng Shang", "Toby Samuel", "Miomir Kecmanovic", "Borna Coric", "Nuno Borges", "Ignacio Buse", "Arthur Fery", "Pablo Llamas Ruiz", "Matteo Arnaldi", "Alexei Popyrin", "Mariano Navone", "Kei Nishikori", "Otto Virtanen", "Michael Zheng", "Quentin Halys", "Chris Rodesch", "Zhizhen Zhang", "Camilo Ugo Carabelli", "Giovanni Mpetshi Perricard", "Soon Woo Kwon", "Alexandre Muller", "Mattia Bellucci", "Martin Landaluce", "Sebastian Ofner", "Terence Atmane", "Rinky Hijikata", "Luca Van Assche"]
urls = []
for name in players:
    clean = name.replace(" ", "")
    urls.extend([f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqq", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqr1", 
                 f"https://www.tennisabstract.com/cgi-bin/player-classic.cgi?p={clean}&f=ACareerqqw1"])
payload = {"urls": urls, "formats": ["html"], "waitFor": 15000}
res = requests.post("http://localhost:3002/v1/batch/scrape", json=payload)
print(f"🚀 Batch C Sent! ID: {res.json().get('id')}")
