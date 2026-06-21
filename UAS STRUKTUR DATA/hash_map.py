class HashMap:
    def __init__(self):
        self.map = {}

    def insert(self, id_pasien, data):
        self.map[id_pasien] = data

    def get(self, id_pasien):
        return self.map.get(id_pasien)
    
    def get_all(self):
        return self.map