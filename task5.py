#Diffrent methon in oop
class Playlist:
    def __init__(self,name):
        self.name=name
        self.song=[]
    def addsong(self,song):
        self.song.append(song)
        print(f"added: {song}")
    def delsong(self,song):
        if song in self.song:
            self.song.remove(song)
            print(f"deleted {song}")
    def display(self):
        print(f"playlist: {self.name}")
        for song in self.song:
            print(song)
my_Playlist=Playlist("Favourites:")
my_Playlist.addsong("humtum")
my_Playlist.addsong("aesay aesay")
my_Playlist.delsong("humtum")
my_Playlist.display()
