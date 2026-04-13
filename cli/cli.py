# cli/cli.py

from analyzer.analyzer import analyze

def run():
    password = input("Enter password: ")

    result = analyze(password)

    print("\n=== RESULT ===")
    print(f"Entropy: {result['entropy']}")
    print(f"Score: {result['score']}/100")
    print(f"Dictionary Match: {result['dictionary']}")
    print(f"Breach: {result['breach']}")
    print(f"Crack Time: {result['crack_time']} seconds")

    print("Patterns:")
    for p in result["patterns"]:
        print(f"- {p}")