from app import topla


def test_toplama():
    assert topla(5, 3) == 8


def test_negatif_sayi():
    assert topla(-5, 3) == -2


def test_sifir():
    assert topla(0, 0) == 0

def test_bilerek_basarisiz():
    assert False
