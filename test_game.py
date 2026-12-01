import pytest
from game import RockPaperScissors, CHOICES

@pytest.fixture
def game():
    return RockPaperScissors()

# --- SMOKE ТЕСТТЕР (Тек негізгі функциялар) ---

@pytest.mark.smoke
def test_player_wins(game):
    """Тас қайшыны жояды."""
    assert game.determine_winner("тас", "қайшы") == "player"

@pytest.mark.smoke
def test_computer_wins(game):
    """Қайшы тасқа ұтылады."""
    assert game.determine_winner("қайшы", "тас") == "computer"

@pytest.mark.smoke
def test_draw(game):
    """Екеуі бірдей таңдаса тең болады."""
    assert game.determine_winner("тас", "тас") == "draw"

# --- REGRESSION ТЕСТТЕР (Толық жиынтық) ---

def test_invalid_choice(game):
    with pytest.raises(ValueError):
        game.determine_winner("бомба", "тас")

def test_play_round_updates_score(game):
    game.play_round("тас")
    score = game.get_score()
    assert score["wins"] + score["losses"] + score["draws"] == 1

def test_reset_score(game):
    game.play_round("тас")
    game.reset_score()
    assert game.get_score()["wins"] == 0
    assert game.get_history() == []

def test_regression_fix(game):
    # Бұл тест тас қайшыны жоятынын қайта тексереді
    assert game.determine_winner("тас", "қайшы") == "player"