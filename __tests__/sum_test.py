def sum(a, b):
    return a + b

def test_sum():
    assert sum(1, 2) == 3
    assert sum(-1, 1) == 0

if __name__ == "__main__":
    test_sum()
