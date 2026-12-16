import pytest
from crawler import _parse_job


def test_parse_job_missing_fields():
    raw = {'jobName': 'QA 工程師'}

    result = _parse_job(raw, 'QA')

    assert result['title'] == "QA 工程師" 
    assert result['company'] == ""  
    assert result['salary'] == "面議" 
    assert result['keyword'] == "QA"

@pytest.mark.parametrize('raw, expected', [
    ({'link': {'job': 'https://www.104.com.tw/job/abc'}}, 'https://www.104.com.tw/job/abc'),
    ({}, ''),
    ({'link': None}, ''),
])
def test_parse_job_url(raw, expected):
    result = _parse_job(raw,'QA')

    assert result['url'] == expected