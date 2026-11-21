# Ticket Calculator

A beginner Python script that checks a rider's height, then uses their age to decide whether the ticket is free, half price or full price.

## What it does

- **Inputs:** age and height, each as a whole number (height is intended in centimetres).
- **Logic:** both values are converted to `int`. Height is checked first, then age with `if` / `elif` / `else`:

  | Condition | Result |
  | --- | --- |
  | height below 120 | `Your height doesn't match` (cannot ride) |
  | height 120+ and age 12 or under | free ticket |
  | height 120+ and age 13 to 18 | 50 percent off |
  | height 120+ and age over 18 | full price |

- **Output:** a welcome line, then the matching message.

The program prints which ticket type applies; it does not calculate a price. Non-integer input raises a `ValueError`, since input is not validated.

## Concepts practised

- Reading user input with `input()`
- Type conversion with `int()`
- Comparison operators (`>=`, `<=`)
- Nested conditions and `if` / `elif` / `else` chains

## How to run

Requires Python 3. The filename contains a space, so quote it:

```bash
python3 "Ticket Calculator.py"
```

## Example sessions

```text
Welcome to the ticket counter
What is your age? 16
What is your height? 140
You receive a 50 percent off on ticket
```

```text
Welcome to the ticket counter
What is your age? 30
What is your height? 110
Your height doesn't match
```

## Files

| File | Description |
| --- | --- |
| `Ticket Calculator.py` | The ticket check script |
| `README.md` | This file |

A beginner Python exercise extending the Age-Height Calculator with an `elif` chain.

## Author

Anshuman Tewary · [GitHub](https://github.com/anshumantewary-pm) · [LinkedIn](https://www.linkedin.com/in/tewary-anshuman/)
