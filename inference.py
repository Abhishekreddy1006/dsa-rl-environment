import requests

BASE_URL = "http://localhost:8000"

def run():
    res = requests.get(f"{BASE_URL}/reset")
    problem = res.json()["problem"]

    print("Problem:", problem)

    if "sum" in problem:
        answer = "6"
    elif "max" in problem:
        answer = "5"
    elif "Reverse" in problem:
        answer = "cba"
    else:
        answer = "0"

    res = requests.post(f"{BASE_URL}/step", json={"answer": answer})
    print("Result:", res.json())

if __name__ == "__main__":
    run()
