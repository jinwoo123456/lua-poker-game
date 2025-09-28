import requests

downlist = [
"https://commons.wikimedia.org/wiki/English_pattern_ace_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_2_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_3_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_4_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_5_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_6_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_7_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_8_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_9_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_10_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_jack_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_queen_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_king_of_clubs.svg",
"https://commons.wikimedia.org/wiki/English_pattern_ace_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_2_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_3_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_4_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_5_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_6_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_7_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_8_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_9_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_10_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_jack_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_queen_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_king_of_diamonds.svg",
"https://commons.wikimedia.org/wiki/English_pattern_ace_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_2_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_3_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_4_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_5_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_6_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_7_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_8_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_9_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_10_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_jack_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_queen_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_king_of_hearts.svg",
"https://commons.wikimedia.org/wiki/English_pattern_ace_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_2_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_3_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_4_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_5_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_6_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_7_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_8_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_9_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_10_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_jack_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_queen_of_spades.svg",
"https://commons.wikimedia.org/wiki/English_pattern_king_of_spades.svg"


]


if __name__ == "__main__":
    for url in downlist:
        res = requests.get(url)
        res.content
        print(f"Down {url}...")
        with open(url.split("/")[-1].replace("File:", ""),"wb") as f:
            f.write(res.content)
            
