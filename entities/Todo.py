class Todo:
    _counter = 0  # Private class variable

    def __init__(self, title="Untitled", is_finished=False):
        # Perbaikan: Gunakan type(self) atau Todo agar memanggil class method dengan benar
        self.id = self._generate_id() 
        self.title = title
        self.is_finished = is_finished

    @classmethod
    def _generate_id(cls):
        cls._counter += 1
        return cls._counter

    @classmethod
    def get_total_created(cls):
        return cls._counter

    def __str__(self):
        status = "✅" if self.is_finished else "❌"
        return f"ID: {self.id:<2} | Task: {self.title:<15} | Status: {status}"