import pytest
from reporter import _salary_bucket


@pytest.mark.parametrize('desc, expected', [
    ('月薪29,999元', '3萬以下'),
    ('月薪30,000元', '3~4萬'),
    ('月薪39,999元', '3~4萬'),
    ('月薪40,000元', '4~5萬'),
    ('月薪49,999元', '4~5萬'),
    ('月薪50,000元', '5~6萬'),
    ('月薪59,999元', '5~6萬'),
    ('月薪60,000元', '6~8萬'),
    ('月薪79,999元', '6~8萬'),
    ('月薪80,000元', '8萬以上'),
])
def test_salary_bucket_boundaries(desc, expected):
    result = _salary_bucket(desc)

    assert result == expected


@pytest.mark.parametrize('desc, expected', [
    ('待遇面議', '面議'),
    ('', '面議'),
    ('時薪200元', '時薪'),
    ('年薪600,000元', '5~6萬'),
    ('月薪40,000~50,000元', '4~5萬'),
])
def test_salary_bucket_formats(desc, expected):
    n_result = _salary_bucket(desc)
    
    assert n_result == expected
