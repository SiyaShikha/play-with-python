from non_repeating import first_non_repeating

def test_list_with_one_non_repeating_value():
    assert first_non_repeating([4, 5, 1, 2, 0, 4]) == 5
    assert first_non_repeating([7]) == 7

def test_list_with_multiple_non_repeating_values():
    assert first_non_repeating([3, 3, 2, 1, 2, 4, 4, 5]) == 1
    assert first_non_repeating([10, 20, 10, 30, 20, 40]) == 30

def test_list_with_all_repeating_values():
    assert first_non_repeating([6, 6, 7, 7, 8, 8]) == None
    assert first_non_repeating([9, 9, 9, 9]) == None

def test_empty_list():
    assert first_non_repeating([]) == None

def test_list_with_single_element():
    assert first_non_repeating([42]) == 42
