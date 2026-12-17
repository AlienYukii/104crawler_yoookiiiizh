import pytest
from crawler import crawl_all


def test_same_job_listed_once():
    config = {'search': {'source': 'sample', 'keywords': ['軟體測試', '測試工程師']}}

    jobs = crawl_all(config)

    assert len(jobs) == 2

def test_unknown_source_raises_error():
    config = {'search': {'source': 'wrong', 'keywords': ['QA']}}   # 填一個打錯的字

    with pytest.raises(ValueError):   # 預期哪一種錯誤？
        crawl_all(config)


@pytest.mark.parametrize('today_only, expected', [
    (True, 1),
    (False,2),
])
def test_today_only(today_only, expected):
    config = {'search': {'source': 'sample', 'keywords': ['QA'], 'today_only': today_only}}

    jobs = crawl_all(config)

    assert len(jobs) == expected