
import pytest
from gio_mon import Basket


def test_pop_one_item():
    basket = Basket(["Phở bò"])

    result = basket.pop()

    assert result == "Phở bò"
    assert basket.items() == []
    assert len(basket) == 0
    assert basket._data[0] is None


def test_pop_empty_basket():
    basket = Basket([])

    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi phần tử"):
        basket.pop()

    assert len(basket) == 0


def test_remove_consecutive_duplicates():
    basket = Basket(["Trà đá", "Trà đá", "Bánh mì"])

    basket.remove("Trà đá")

    assert basket.items() == ["Trà đá", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 1


def test_remove_missing_item():
    basket = Basket(["Phở bò", "Bánh mì"])

    with pytest.raises(ValueError, match="không tìm thấy món"):
        basket.remove("Cơm tấm")

    assert basket.items() == ["Phở bò", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 2
