import tkinter as tk
from tkinter import messagebox

# ==========================================
# OOP SECTION
# ==========================================

class Movie:
    def __init__(self):
        self.__movies = {}

    def set_movies(self, movies):
        self.__movies = movies

    def get_movies(self):
        return self.__movies

    def recommend(self):
        pass

class HappyMovie(Movie):
    def __init__(self):
        super().__init__()
        self.set_movies({
            "3 Idiots": ("Comedy", " 4.8/5"),
            "Finding Nemo": ("Adventure", " 4.7/5"),
            "Toy Story": ("Animation", " 4.6/5")
        })

    def recommend(self):
        return self.get_movies()

class SadMovie(Movie):
    def __init__(self):
        super().__init__()
        self.set_movies({
            "Titanic": ("Romance", " 4.9/5"),
            "The Fault In Our Stars": ("Drama", " 4.7/5"),
            "A Walk To Remember": ("Drama", " 4.6/5")
        })

    def recommend(self):
        return self.get_movies()

class ActionMovie(Movie):
    def __init__(self):
        super().__init__()
        self.set_movies({
            "John Wick": ("Action", " 4.8/5"),
            "Avengers Endgame": ("Action", " 4.9/5"),
            "Mission Impossible": ("Thriller", " 4.7/5")
        })

    def recommend(self):
        return self.get_movies()

class ComedyMovie(Movie):
    def __init__(self):
        super().__init__()
        self.set_movies({
            "Home Alone": ("Comedy", " 4.8/5"),
            "The Mask": ("Comedy", " 4.7/5"),
            "Mr Bean Holiday": ("Comedy", " 4.6/5")
        })

    def recommend(self):
        return self.get_movies()

# ==========================================
# GUI SECTION
# ==========================================

class CinemaHub:

    def __init__(self, root):
        self.root = root
        self.root.title("Cinema Hub")
        self.root.geometry("1100x700")
        self.root.configure(bg="#141414")

        self.show_intro()

    # =========================
    # NEW PROFESSIONAL INTRO
    # =========================

    def show_intro(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        # MAIN HEADER
        tk.Label(
            self.root,
            text="CINEMA HUB",
            font=("Arial", 34, "bold"),
            bg="#E50914",
            fg="white",
            pady=25
        ).pack(fill="x")

        # TAGLINE
        tk.Label(
            self.root,
            text="Your Personal Movie Mood Recommendation System",
            font=("Arial", 18, "bold"),
            bg="#141414",
            fg="white"
        ).pack(pady=25)

        # DESCRIPTION BOX
        desc = tk.Label(
            self.root,
            text=
            "Welcome to Cinema Hub \n\n"
            "Discover movies based on your mood instantly.\n"
            "We help you find the perfect film for every emotion:\n\n"
            "Happy • Sad • Action • Comedy\n",
            font=("Arial", 13),
            bg="#1F1F1F",
            fg="white",
            padx=20,
            pady=20,
            justify="center"
        )
        desc.pack(pady=10)

        # FEATURES BOX
        features = tk.Label(
            self.root,
            text=
            "Features:\n"
            "Mood-based recommendations\n"
            "Clean cinema-style interface\n"
            "Fast & simple navigation\n"
            "Beginner-friendly design",
            font=("Arial", 12, "bold"),
            bg="#262626",
            fg="white",
            padx=20,
            pady=15,
            justify="left"
        )
        features.pack(pady=15)

        # START BUTTON
        tk.Button(
            self.root,
            text=" START EXPERIENCE",
            font=("Arial", 15, "bold"),
            bg="#E50914",
            fg="white",
            width=25,
            command=self.show_dashboard
        ).pack(pady=20)

        # EXIT BUTTON
        tk.Button(
            self.root,
            text="EXIT",
            font=("Arial", 12),
            bg="gray",
            fg="white",
            width=15,
            command=self.root.destroy
        ).pack()

        # FOOTER
        tk.Label(
            self.root,
            text="Team A | Cinema Hub Project",
            bg="black",
            fg="white",
            pady=10
        ).pack(side="bottom", fill="x")

    # =========================
    # DASHBOARD (UNCHANGED)
    # =========================

    def show_dashboard(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(
            self.root,
            text="CINEMA HUB - MOVIE MOOD RECOMMENDER",
            font=("Arial", 22, "bold"),
            bg="#E50914",
            fg="white",
            pady=15
        ).pack(fill="x")

        nav = tk.Frame(self.root, bg="black")
        nav.pack(fill="x")

        tk.Button(nav, text="Home", command=self.show_dashboard).pack(side="left", padx=5)
        tk.Button(nav, text="About", command=self.show_about).pack(side="left", padx=5)
        tk.Button(nav, text="Clear", command=self.clear_data).pack(side="left", padx=5)
        tk.Button(nav, text="Exit", command=self.root.destroy).pack(side="right", padx=5)

        main = tk.Frame(self.root, bg="#141414")
        main.pack(fill="both", expand=True)

        sidebar = tk.Frame(main, bg="#1F1F1F", width=250)
        sidebar.pack(side="left", fill="y")

        tk.Label(
            sidebar,
            text="SELECT MOOD",
            font=("Arial", 14, "bold"),
            bg="#1F1F1F",
            fg="white"
        ).pack(pady=20)

        tk.Button(sidebar, text="HAPPY", bg="#2E7D32", fg="white",
                  command=lambda: self.show_movies(HappyMovie())).pack(pady=10)

        tk.Button(sidebar, text="SAD", bg="#1565C0", fg="white",
                  command=lambda: self.show_movies(SadMovie())).pack(pady=10)

        tk.Button(sidebar, text="ACTION", bg="#C62828", fg="white",
                  command=lambda: self.show_movies(ActionMovie())).pack(pady=10)

        tk.Button(sidebar, text="COMEDY", bg="#EF6C00", fg="white",
                  command=lambda: self.show_movies(ComedyMovie())).pack(pady=10)

        content = tk.Frame(main, bg="#141414")
        content.pack(side="right", fill="both", expand=True)

        self.movie_frame = tk.LabelFrame(
            content,
            text=" Recommended Movies Zone ",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#E50914",
            padx=10,
            pady=10
        )
        self.movie_frame.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(
            self.movie_frame,
            text="Lights • Camera • Action • Emotion",
            font=("Arial", 11),
            fg="gray",
            bg="white"
        ).pack()

        tk.Label(
            self.movie_frame,
            text="Where Every Mood Finds a Movie",
            font=("Arial", 12, "bold"),
            fg="#E50914",
            bg="white"
        ).pack(pady=5)

        self.result_box = tk.Text(
            self.movie_frame,
            font=("Arial", 12),
            bg="#F8F8F8"
        )
        self.result_box.pack(fill="both", expand=True)

        tk.Label(
            content,
            text="Movies Available: 12 | Categories: 4 | Status: Active",
            font=("Arial", 11, "bold"),
            bg="#262626",
            fg="white",
            pady=10
        ).pack(fill="x", padx=20, pady=10)

        tk.Label(
            self.root,
            text="Team A | Members: Rafia, Umer Liaquat, Shahid, Zahra, Hamza, Jaweria",
            bg="black",
            fg="white",
            font=("Arial", 10, "bold"),
            pady=10
        ).pack(side="bottom", fill="x")

    # FUNCTIONS (UNCHANGED)

    def show_movies(self, movie_object):
        self.result_box.delete(1.0, tk.END)

        for name, details in movie_object.recommend().items():
            genre = details[0]
            rating = details[1]

            self.result_box.insert(
                tk.END,
                f"Movie: {name}\n"
                f"Genre: {genre}\n"
                f"{rating}\n"
                f"{'-'*40}\n"
            )

    def clear_data(self):
        self.result_box.delete(1.0, tk.END)

    def show_about(self):
        messagebox.showinfo(
            "About",
            "Cinema Hub Project\nTeam A Movie Recommender"
        )

# RUN
root = tk.Tk()
app = CinemaHub(root)
root.mainloop()
