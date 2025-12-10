from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Input, Button, Static
from recommender import recommend

class MovieTUI(App):
    CSS = """
    Screen {
        align: center middle;
    }
    #box {
        width: 60%;
        height: auto;
        border: round white;
        padding: 2;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("🎬 Movie Recommendation System (TUI)", id="title")
        yield Static("Enter a movie name below:", id="label")
        yield Input(placeholder="Type movie name...", id="movie_input")
        yield Button("Get Recommendations", id="submit")
        yield Static("", id="output")
        yield Footer()

    async def on_button_pressed(self, event: Button.Pressed):
        movie = self.query_one("#movie_input").value
        results = recommend(movie)

        text = "\n".join(f"- {m}" for m in results)
        self.query_one("#output").update(f"\nRecommended Movies:\n{text}")

if __name__ == "__main__":
    MovieTUI().run()
