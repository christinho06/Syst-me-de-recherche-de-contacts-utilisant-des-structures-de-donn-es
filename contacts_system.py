class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        node = Node(contact)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def forward(self):
        current = self.head
        contacts = []
        while current:
            contacts.append(current.contact)
            current = current.next
        return contacts

    def backward(self):
        current = self.tail
        contacts = []
        while current:
            contacts.append(current.contact)
            current = current.prev
        return contacts


def kmp_search(text, pattern):
    """Retourne True si pattern est une sous-chaîne de text (insensible à la casse)."""
    text = text.lower()
    pattern = pattern.lower()
    n, m = len(text), len(pattern)
    if m == 0:
        return True

    # Construction de la table de préfixes (LPS)
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    # Recherche KMP
    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:
            return True
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return False


class ContactSystem:
    def __init__(self):
        self.dll = DoublyLinkedList()
        self.hash_table = {}  # name -> Contact

    def add_contact(self, name, phone):
        if name in self.hash_table:
            print(f"Un contact avec le nom '{name}' existe déjà.")
            return
        contact = Contact(name, phone)
        self.dll.append(contact)
        self.hash_table[name] = contact
        print("Contact ajouté.")

    def search_by_keyword(self, keyword):
        results = [c for c in self.dll.forward() if kmp_search(c.name, keyword)]
        if results:
            for c in results:
                print(f"Correspondance trouvée : {c}")
        else:
            print("Aucun contact trouvé.")

    def search_by_name(self, name):
        contact = self.hash_table.get(name)
        if contact:
            print(f"Contact trouvé : {contact}")
        else:
            print("Aucun contact avec ce nom exact.")

    def display_forward(self):
        contacts = self.dll.forward()
        if not contacts:
            print("Aucun contact enregistré.")
        else:
            print("Affichage (ordre direct) :")
            for i, c in enumerate(contacts, 1):
                print(f"  {i}. {c}")

    def display_backward(self):
        contacts = self.dll.backward()
        if not contacts:
            print("Aucun contact enregistré.")
        else:
            print("Affichage (ordre inverse) :")
            for i, c in enumerate(contacts, 1):
                print(f"  {i}. {c}")


def menu():
    system = ContactSystem()
    options = (
        "1. Ajouter un contact",
        "2. Recherche par mot-clé",
        "3. Recherche par nom exact",
        "4. Afficher tout (Suivant)",
        "5. Afficher tout (retour arrière)",
        "6. Sortie",
    )

    while True:
        print("\n" + "\n".join(options))
        choice = input("\nSaisissez l'option : ").strip()

        if choice == "1":
            name = input("Nom : ").strip()
            phone = input("Téléphone : ").strip()
            system.add_contact(name, phone)

        elif choice == "2":
            keyword = input("Mot-clé de recherche : ").strip()
            system.search_by_keyword(keyword)

        elif choice == "3":
            name = input("Nom exact : ").strip()
            system.search_by_name(name)

        elif choice == "4":
            system.display_forward()

        elif choice == "5":
            system.display_backward()

        elif choice == "6":
            print("Au revoir !")
            break

        else:
            print("Option invalide. Veuillez choisir entre 1 et 6.")


if __name__ == "__main__":
    menu()
