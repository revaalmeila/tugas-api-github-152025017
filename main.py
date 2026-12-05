import requests

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.RequestException:
        return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    except requests.RequestException:
        return None

def tampilkan_profil(data):
    print("\n===================================")
    print("       GITHUB PROFILE VIEWER")
    print("===================================")

    print("Username       :", data["login"])
    print("Nama           :", data["name"])
    print("Public Repos   :", data["public_repos"])
    print("Followers      :", data["followers"])
    print("Following      :", data["following"])
    print("Created At     :", data["created_at"])

    print("===================================")

def main():
    username = input("Masukkan username GitHub: ")

    data = ambil_user(username)

    if data is None:
        print("\nUser tidak ditemukan atau terjadi kesalahan!")
        return

    tampilkan_profil(data)

    repos = ambil_repo(username)

    if repos is None:
        print("\nGagal mengambil daftar repository.")
        return

    print("\n5 REPOSITORY PERTAMA")
    print("-----------------------------------")

    for repo in repos[:5]:
        print("Nama Repository :", repo["name"])
        print("Bahasa          :", repo["language"])
        print("-----------------------------------")

if __name__ == "__main__":
    main()
