from hotspot_app.analyzer import build_report, detect_category
from hotspot_app.models import Post


def test_detect_category_beauty():
    post = Post(id="1", title="抗老护肤流程", content="面霜和精华搭配", tags=["护肤"])
    assert detect_category(post) == "美妆护肤"


def test_build_report_sorting():
    p1 = Post(id="1", title="A", content="", tags=[], likes=100)
    p2 = Post(id="2", title="B", content="", tags=[], comments=100)
    report = build_report([p1, p2], top_n=2)
    assert report.top_posts[0]["id"] == "2"
    assert len(report.topic_summary) >= 1
