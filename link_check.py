import requests


def domain_exists(domain):
    reply = requests.get(
        "https://dns.google/resolve",
        params={"name": domain, "type": "A"},
        timeout=5,
    )
    reply.raise_for_status()
    return reply.json()["Status"] == 0    # 0 = found, 3 = no such domain


if __name__ == "__main__":
    for domain in ["python.org", "parcelo-pay.example", "example.com"]:
        print(domain, "->", domain_exists(domain))
