
from jobfeed.feed import search


def sample_jobs():
    return [
        {
            "id": "1",
            "title": "Data Analyst",
            "company": "Alpha",
            "city": "Pune",
            "experience": "0-1 years",
            "posted_on": "2026-11-20",
            "url": "https://example.com/1"
        },
        {
            "id": "2",
            "title": "Python Developer",
            "company": "Beta",
            "city": "bangalore",
            "experience": "3+ years",
            "posted_on": "2026-11-25",
            "url": "https://example.com/2"
        },
        {
            "id": "3",
            "title": "Senior Data Analyst",
            "company": "Gamma",
            "city": "Pune",
            "experience": "Internship",
            "posted_on": "2026-11-28",
            "url": "https://example.com/3"
        }
    ]


def test_search_filters_by_city():
    results = search(sample_jobs(), city="Pune")

    assert len(results) == 2
    assert all(job["city"] == "Pune" for job in results)


def test_search_filters_role_without_case_sensitivity():
    results = search(sample_jobs(), role_contains="ANALYST")

    assert len(results) == 2
    assert all("analyst" in job["title"].casefold() for job in results)


def test_search_filters_fresher_jobs_by_default():
    results = search(sample_jobs())

    assert len(results) == 2
    assert all(job["experience"] in ("0-1 years", "Internship") for job in results)


def test_search_can_include_non_fresher_jobs():
    results = search(sample_jobs(), fresher_only=False)

    assert len(results) == 3


def test_search_returns_newest_jobs_first():
    results = search(sample_jobs(), fresher_only=False)

    dates = [job["posted_on"] for job in results]

    assert dates == sorted(dates, reverse=True)
