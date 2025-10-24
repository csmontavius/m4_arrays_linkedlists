# Module 4: Array-Based Sequences & Linked Lists (Python)

This repo contains three deliverables:
1. **Infix/Postfix Expressions** — `stack.py`, `infix_postfix.py`, `tests/test_infix_postfix.py`
2. **Singly Linked List** — `singly_linked_list.py`, `tests/test_singly_linked_list.py`
3. **Split Evens–Odds** — `split_evens_odds.py`, `tests/test_split_evens_odds.py`

## Run Tests
```bash
python src/tests/test_stack.py
python src/tests/test_infix_postfix.py
python src/tests/test_singly_linked_list.py
python src/tests/test_split_evens_odds.py
```

## Notes
- `stack.py` follows the Adapter Pattern and exposes only stack operations.
- `infix_postfix.py` implements Shunting Yard (infix→postfix) and a postfix evaluator.
- `singly_linked_list.py` implements required list operations, `remove_all()`, and `display_reverse_nr()` using a stack.
- `split_evens_odds.py` splits by **re-linking nodes** (no new nodes created), and empties the original list.
