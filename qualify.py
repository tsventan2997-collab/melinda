"""Offline screening for channel leads. No network or CRM access."""
import csv, sys

def screen(row):
    if row['allowed'] != 'yes' or row['blocked'] != 'no':
        return 'HOLD: check territory and account restrictions'
    days = row['days_since_contact']
    if days != 'never':
        if not days.isdecimal():
            return 'HOLD: check contact history'
        if int(days) < 30:
            return 'HOLD: recent contact'
    if row['category_match'] != 'yes' or not row['source'].strip():
        return 'RESEARCH: verify category fit'
    if row['dealer_network'] != 'yes':
        return 'RESEARCH: verify reseller coverage'
    return 'REVIEW: potential distributor, buying intent unknown'

if __name__ == '__main__':
    with open(sys.argv[1] if len(sys.argv)>1 else 'demo.csv',encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            print(row['company'],screen(row),sep=' | ')
