from hisob import qosh, ayir, kopaytir


def test_qosh():
    assert qosh(2, 3) == 5


def test_ayir():
    assert ayir(5, 3) == 2


def test_kopaytir():
    assert kopaytir(4, 3) == 12
