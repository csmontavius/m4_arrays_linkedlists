import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))


from split_evens_odds import SplitEvensOdds

base = SplitEvensOdds()
base.build_list_forward([9,8,7,6,5,4,3,2,1,0])  # final list: 0..9
print("Original:", base.display())

evens, odds = base.split_even_odd()
print("After split, original:", base.display())
print("Evens:", evens.display())
print("Odds:", odds.display())
