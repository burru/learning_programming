import sys

data = sys.stdin.read()
sys.stdout.write("Enter some text (Ctrl+D to end input):\n")

if data == "":
    print(f"You typed: {data}")
    sys.exit(0)

print(f"You typed: {data}")