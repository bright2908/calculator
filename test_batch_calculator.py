from batch_calculator import process_calculation

def test_batch_subtraction():
    result = process_calculation("subtract", "8", "4")
    assert result == ("OK", 4, "")
