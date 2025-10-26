import requests
from bs4 import BeautifulSoup
import csv
import pdb

def get_lotto_data(year):
    url = f"https://www.lottonumbers.com/powerball/numbers/{year}"
    response = requests.get(url)
    # pdb.set_trace()
    soup = BeautifulSoup(response.content, 'html.parser')
    results = []

    for div in soup.find_all('div', {'class': 'results-vsmall archive-list'}):
        date = div.find('div', {'class': 'date'}).get_text(strip=True).split()[2:]
        date = " ".join(date)
        jackpot = div.find('div', {'class': 'jackpot'}).find('span').get_text()
        rollover = div.find('div', {'class': 'jackpot'}).find('span', {'class': 'rollover'}).get_text()
        numbers = [int(span.get_text()) for span in div.find_all('li', {'class': 'ball ball'})]
        powerball = int(div.find('li', {'class': 'ball powerball'}).find('span').get_text())
        powerplay = int(div.find('li', {'class': 'ball power-play'}).find('span').get_text())
        href = div.find('a', {'class': 'btn'})['href']
        pdb.set_trace()
        results.append({'Date': date,
                        'Jackpot': jackpot,
                        'Rollover': rollover,
                        'Numbers': numbers,
                        'Powerball': powerball,
                        'PowerPlay': powerplay,
                        'Url': href})

    return results

def save_to_csv(results, filename):
    with open(filename, "w", newline="") as csvfile:
        fieldnames=['Date', 'Jackpot',  'Rollover', 'Numbers', 'Powerball', 'PowerPlay', 'Url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for result in results:
            writer.writerow({'Date': result['Date'],
                             'Jackpot': result['Jackpot'],
                             'Rollover': result['Rollover'],
                             'Numbers': ", ".join(map(str, result['Numbers'])),
                             'Powerball': result['Powerball'],
                             'PowerPlay': result['PowerPlay']
                             })

if __name__ == "__main__":
    all_results = []
    for year in range(2016, 2024):
        results = get_lotto_data(year)
        all_results.extend(results)
    save_to_csv(all_results, "powerball_results.csv")

