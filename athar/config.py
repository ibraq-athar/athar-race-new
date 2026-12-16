"""Athar program constants — the single place to change rates, quotas and prizes.

Every value here was confirmed by the program owner (Asmaa) in October 2026.
If you change one, change it in the two page templates too (search for FX / QUOTA in
templates/internal.html), because the internal page re-computes in the browser when a
file is uploaded there.
"""

# Fixed company FX rates to SAR. Sales and targets arrive in each country's own currency.
# NEVER add two currencies together; convert to SAR first.
FX = {"KSA": 1.0, "UAE": 1.02, "Oman": 9.75, "Kuwait": 12.30, "Bahrain": 10.0, "Qatar": 1.03}

# Country (from the target file) -> prize market
MARKET = {"KSA": "KSA", "UAE": "UAE", "Oman": "Oman", "Kuwait": "KW-BH", "Bahrain": "KW-BH", "Qatar": "Qatar"}

# Prize seats per market (40 in total, car excluded)
QUOTA = {"KSA": 34, "UAE": 2, "Oman": 2, "KW-BH": 2}
SMALL_MARKETS = ("UAE", "Oman", "KW-BH")      # 1st place = phone (B), 2nd place = gold bar (E)
PER_CATEGORY = 10                              # 10 phones, 10 iPads, 10 watches, 10 gold bars

# Car (A): company-wide race, minimum projected/actual sales in SAR
CAR_MIN_SAR = 300_000

PRIZE = {"A": "سيارة", "B": "جوال ذكي", "C": "آيباد", "D": "ساعة ذكية", "E": "سبيكة ذهب"}

# Branches that never take part (EXBUAE = temporary UAE exhibition, closed)
EXCLUDE = {"EXBUAE"}

# Prize withdrawn after the month's review: the branch loses its prize, the seat stays empty
# and the others in that category move up (Oct 2026: RYDANUDPRK removed from smart watches)
WITHDRAWN = {"2026-10": {"RYDANUDPRK"}}

# Months already announced with the classic podium page (templates/winners.html); later months get the show (templates/show.html)
CLASSIC_WINNERS = {"2026-10"}

# Management's approved winners list for a month: replaces the calculated winners, achievements and names.
# (prize, branch, achievement, {employee number: full name}) — for the car (A) the whole team in prize order.
# Full names are shown on the public page, as management asked (Dec 2026).
FINAL = {"2026-11": [
    ("A", "JEDNRTHWLK", 3.418, {"2575": "Ahmed Mutlaq Ahmed Alomayri", "7071": "Anas Abdulelah S Hadi", "5165": "Abdulaziz Ahmed Ali Al Yami", "6295": "Turki Obaidallah A Al Shaikh"}),
    ("B", "NAKHELMALL", 2.502, {"2873": "Fawaz Faisal O Almutairi"}),
    ("B", "WATANIYAHB", 1.786, {"6557": "Mayah Fawaz m Al Dhafeeri"}),
    ("B", "DMMMARINA", 1.384, {"5618": "Makkiyyah Hussain A Alhakeem"}),
    ("B", "TOWNSQJED", 1.309, {"1610": "Sami Atiah Souab Alsuhaymi"}),
    ("B", "KWT360MALL", 1.258, {"3318": "Mohamed Ahmed A Elsayed"}),
    ("B", "KWTALDABOS", 1.215, {"2502": "Hassan Mohammed Ismail Awadalla"}),
    ("B", "RYDTWIQDIS", 1.176, {"2543": "Ibrahim Abdullah O Alhadhariti"}),
    ("B", "MAKDNACNTR", 1.138, {"3087": "Eman Fayez M AlQarni"}),
    ("B", "ARARMALL", 1.126, {"5457": "Abdullah Muhaydi Radean Al Anazi"}),
    ("C", "WADILABAN", 1.108, {"1656": "Ali Mohammed M Asiri"}),
    ("C", "DEERFIELDS", 1.105, {"2056": "Mohamed Elsaywd Ahmed Abouelnaga"}),
    ("C", "DEERFIELD2", 1.104, {"2781": "Eslam Mohamed Abdelmniem Elsalamony"}),
    ("C", "HAMDANIIYA", 1.092, {"5734": "Abdulaziz Hussain M Alahmari"}),
    ("C", "AZIZIARYD", 1.069, {"5008": "Khalid Ali Yahya Salami"}),
    ("C", "JEDMUSADIA", 1.052, {"5636": "Mohammed Ahmed A Alghamdi"}),
    ("C", "ARARMHMDIA", 1.018, {"7120": "Khaled Hamed K Alenezi"}),
    ("C", "MEDIMAMBUK", 1.012, {"5513": "Yasir Ghanem M Al Johani"}),
    ("C", "MAKADANPLZ", 1.001, {"5670": "Jana Muhassin H Allahyani"}),
]}

# Personal employee POS accounts look like "1238-Abdellah", "6253 -WAlotibi" or "Aalzhrani-6563".
# Anything else (shared/branch accounts) is ignored when picking the branch's winner.
EMP_PATTERN = r"(^\d{3,}\s*-)|(-\s*\d{3,}$)"

# One employee with more than this share of the branch's sales -> flag for review
REVIEW_SHARE = 0.60
