from app.etl import run_etl

def test_run_etl():
    df = run_etl("data/sample_data.csv")
    assert not df.empty
