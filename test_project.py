from project import can_do, can_afford, save_game, load_game, PiXiu

def test_can_afford():
    assert can_afford(10, 5) is True
    assert can_afford(3, 5) is False

def test_can_do():
    assert can_do(10, 5) is True
    assert can_do(3, 5) is False

def test_save_and_load(tmp_path):
    file = tmp_path / "save.csv"
    pixiu = PiXiu("Test", 10, 20)

    save_game(pixiu, file)
    loaded = load_game(file)

    assert loaded.name == "Test"
    assert loaded.IQ == 10
    assert loaded.money == 20
