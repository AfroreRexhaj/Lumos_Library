class LibraryBook:
    def __init__(self, name, writer):
        self.name = name
        self.writer = writer
        self.borrowed_by = None
    
    def __str__(self):
        status = (
            f"Aktualisht i huazuar nga: {self.borrowed_by}"
            if self.borrowed_by else
            "Aktualisht i lirë"
        )
        return f"Libri: {self.name}, Autori: {self.writer}, Statusi: {status}"
