import pytest
from app import _location_rank



def test_missing_location_ranks_last():
    job = {}

    result = _location_rank(job)

    assert result == 5

@pytest.mark.parametrize('location, expected', [
    ('桃園市中壢區', 0),
    ('新竹市東區', 1),
    ('新竹縣竹北市', 2),
    ('台北市內湖區', 3),
    ('新北市板橋區', 4),
    ('高雄市前鎮區', 5),
])
def test_location_rank(location, expected):
    job = {'location': location}

    result = _location_rank(job)

    assert result == expected