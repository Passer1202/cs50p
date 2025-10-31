import seasons

def test_seasons():
    assert seasons.convert_int_to_english_by_inflect(114514) == seasons.convert_int_to_english(114514)
    assert seasons.convert_int_to_english_by_inflect(226169816) == seasons.convert_int_to_english(226169816)
    assert seasons.convert_int_to_english_by_inflect(100000) == seasons.convert_int_to_english(100000)
    assert seasons.convert_int_to_english_by_inflect(749419891) == seasons.convert_int_to_english(749419891)
    assert seasons.convert_int_to_english_by_inflect(99) == seasons.convert_int_to_english(99)