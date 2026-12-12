from capteurs import moyenne, depasse_seuil


def test_moyenne():
    assert moyenne([1, 2, 3]) == 2


def test_depasse_seuil_vrai():
    assert depasse_seuil(10, 5) is True


def test_depasse_seuil_faux():
    assert depasse_seuil(3, 5) is False
