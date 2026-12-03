
import sys

if len(sys.argv) != 2:
    print("Podaj jeden argument.", file=sys.stderr)
    sys.exit(2)

argument = sys.argv[1]

if not argument.isascii() or not argument.isdigit():
    print("Podaj liczbę składającą się z cyfr od 0 do 9", file=sys.stderr)
    sys.exit(2)

liczba = int(argument)

if liczba < 5:
    print("OK")
    sys.exit(0)
else:
    print("ALARM")
    sys.exit(1)

