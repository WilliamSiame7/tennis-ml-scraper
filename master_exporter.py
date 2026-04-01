import json
import pandas as pd
from bs4 import BeautifulSoup
import re
import glob

def clean_pct(val):
    try:
        val = val.strip()
        if not val or val == '-': return 0.0
        if '%' in val:
            return float(val.replace('%', '')) / 100
        if '/' in val:
            parts = val.split('/')
            return float(parts[0]) / float(parts[1])
        return float(val)
    except:
        return 0.0

def parse_tennis_html(html_content, player_name):
    if not html_content or not isinstance(html_content, str):
        return []
    soup = BeautifulSoup(html_content, 'html.parser')
    table = soup.find('table', id='matches')
    if not table:
        return []

    matches = []
    body = table.find('tbody')
    rows = body.find_all('tr') if body else table.find_all('tr')[1:]
    
    for row in rows:
        cols = row.find_all('td')
        if len(cols) < 8: continue
        try:
            matches.append({
                "player": player_name,
                "date": cols[0].text.strip() if len(cols) > 0 else "",
                "tournament": cols[1].text.strip() if len(cols) > 1 else "",
                "score": cols[2].text.strip() if len(cols) > 2 else "",
                "ace_pct": clean_pct(cols[10].text.strip()) if len(cols) > 10 else 0,
                "df_pct": clean_pct(cols[11].text.strip()) if len(cols) > 11 else 0,
                "1st_in": clean_pct(cols[12].text.strip()) if len(cols) > 12 else 0,
                "1st_won": clean_pct(cols[13].text.strip()) if len(cols) > 13 else 0,
                "2nd_won": clean_pct(cols[14].text.strip()) if len(cols) > 14 else 0
            })
        except:
            continue
    return matches

all_matches = []
json_files = ['data_A.json', 'data_B.json', 'data_C.json', 'top_100_partial.json']

for filename in json_files:
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            entries = data.get('data', []) if isinstance(data, dict) else []
            count_before = len(all_matches)
            for entry in entries:
                if isinstance(entry, dict) and entry.get('success'):
                    url = entry.get('url', '')
                    html = entry.get('html', '')
                    p_match = re.search(r'p=([^&]+)', url)
                    p_name = p_match.group(1) if p_match else "Unknown"
                    all_matches.extend(parse_tennis_html(html, p_name))
            print(f"📖 {filename}: Found {len(all_matches) - count_before} matches.")
    except Exception as e:
        print(f"⚠️ Skipped {filename}: {e}")

if all_matches:
    df = pd.DataFrame(all_matches).drop_duplicates()
    df.to_csv('top100_career_stats.csv', index=False)
    print(f"\n🏆 SUCCESS! {len(df)} total matches exported to top100_career_stats.csv")
else:
    print("\n❌ No matches found. Check if the table ID is 'matches' in all files.")
