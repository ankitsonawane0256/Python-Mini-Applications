import pygame
import os

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Get the folder where music_player.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SONGS_DIR = os.path.join(BASE_DIR, "songs")

current_song = None


# ---------------- SHOW SONGS ----------------
def show_songs():
    if not os.path.exists(SONGS_DIR):
        print("\n❌ Songs folder not found!")
        print("Create a folder named 'songs' inside the Music Player folder.")
        return []

    songs = [
        song for song in os.listdir(SONGS_DIR)
        if song.lower().endswith((".mp3", ".wav", ".ogg"))
    ]

    print("\n===== SONGS =====")

    if not songs:
        print("❌ No music files found.")
        print("Put MP3, WAV or OGG files inside the songs folder.")
        return []

    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song}")

    return songs


# ---------------- PLAY SONG ----------------
def play_song():
    global current_song

    songs = show_songs()

    if not songs:
        return

    try:
        choice = int(input("\nEnter song number: "))

        if choice < 1 or choice > len(songs):
            print("❌ Invalid song number.")
            return

        song = songs[choice - 1]
        song_path = os.path.join(SONGS_DIR, song)

        try:
            pygame.mixer.music.load(song_path)
            pygame.mixer.music.play()

            current_song = song

            print("\n▶️ Now Playing:")
            print(song)

        except pygame.error as e:
            print("\n❌ Cannot play this song.")
            print("This file may be corrupted or unsupported by pygame.")
            print("Error:", e)

    except ValueError:
        print("❌ Please enter a valid number.")


# ---------------- PAUSE ----------------
def pause_song():
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
        print("\n⏸️ Music paused.")
    else:
        print("\n❌ No music is currently playing.")


# ---------------- RESUME ----------------
def resume_song():
    pygame.mixer.music.unpause()

    if current_song:
        print("\n▶️ Music resumed.")
        print("Playing:", current_song)
    else:
        print("\n❌ No song selected.")


# ---------------- STOP ----------------
def stop_song():
    pygame.mixer.music.stop()

    if current_song:
        print("\n⏹️ Music stopped.")
    else:
        print("\n❌ No music is playing.")


# ---------------- MUSIC PLAYER ----------------
def music_player():

    print("\n================================")
    print("       🎵 MUSIC PLAYER 🎵")
    print("================================")

    while True:

        print("\n1. Show Songs")
        print("2. Play Song")
        print("3. Pause")
        print("4. Resume")
        print("5. Stop")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_songs()

        elif choice == "2":
            play_song()

        elif choice == "3":
            pause_song()

        elif choice == "4":
            resume_song()

        elif choice == "5":
            stop_song()

        elif choice == "6":
            pygame.mixer.music.stop()
            print("\nThank you for using Music Player! 🎵")
            break

        else:
            print("\n❌ Invalid choice.")
            print("Please select a number from 1 to 6.")


# ---------------- START PROGRAM ----------------
try:
    music_player()

except KeyboardInterrupt:
    print("\n\nMusic Player closed.")

finally:
    pygame.mixer.quit()
    pygame.quit()