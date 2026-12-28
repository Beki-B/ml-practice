from preprocess import normalize

def test_normalize_basic():
    assert normalize([0,5,10]) == [0.0,0.5,1.0]

def test_normalize_constant_values():
    assert normalize([3,3,3]) == [0.0,0.0,0.0]

def test_normalize_challenge():
    assert normalize([-5,0,5]) == [0.0,0.5,1.0]