from typing import Self

import pytest

import chromalib


def test_default_values() -> None:
    color = chromalib.Color()
    assert color.rgb_float == (0.0, 0.0, 0.0)

def test_clamp() -> None:
    assert chromalib.Color(red=2.0, green=0.5, blue=-2.0).rgb_float == (1.0, 0.5, 0.0)

def test_equal() -> None:
    assert chromalib.Color() == chromalib.Color()

def test_not_equal() -> None:
    assert chromalib.Color(red=0.1) != chromalib.Color(red=0.0)

class TestColorGetConversions:
    @pytest.fixture
    def color(self: Self) -> chromalib.Color:
        return chromalib.Color(red=0.4, green=0, blue=1)

    @pytest.fixture
    def final_color(self: Self) -> chromalib.Color:
        return chromalib.Color(red=0.4, green=0, blue=1)

    def test_get_bgr_decimal(self: Self, color: chromalib.Color) -> None:
        assert color.bgr_decimal == 16711782

    def test_get_hsv_float(self: Self, color: chromalib.Color) -> None:
        assert color.hsv_float == pytest.approx((264/360, 1.0, 1.0))

    def test_get_rgb_float(self: Self, color: chromalib.Color) -> None:
        assert color.rgb_float == (0.4, 0.0, 1.0)

    def test_get_rgb_int(self: Self, color: chromalib.Color) -> None:
        assert color.rgb_int == (102, 0, 255)

class TestColorSetConversions:
    @pytest.fixture
    def color(self: Self) -> chromalib.Color:
        return chromalib.Color()

    @pytest.fixture
    def final_color(self: Self) -> chromalib.Color:
        return chromalib.Color(red=0.4, green=0, blue=1)

    def test_set_bgr_decimal(self: Self, color: chromalib.Color, final_color: chromalib.Color) -> None:
        color.bgr_decimal = 16711782
        assert color.rgb_float == pytest.approx(final_color.rgb_float)

    def test_set_hsv_float(self: Self, color: chromalib.Color, final_color: chromalib.Color) -> None:
        color.hsv_float = (264/360, 1.0, 1.0)
        assert color.rgb_float == pytest.approx(final_color.rgb_float)

    def test_set_rgb_float(self: Self, color: chromalib.Color, final_color: chromalib.Color) -> None:
        color.rgb_float = (0.4, 0.0, 1.0)
        assert color.rgb_float == pytest.approx(final_color.rgb_float)

    def test_set_rgb_int(self: Self, color: chromalib.Color, final_color: chromalib.Color) -> None:
        color.rgb_int = (102, 0, 255)
        assert color.rgb_float == pytest.approx(final_color.rgb_float)

class TestColorArithmetic:
    @pytest.fixture
    def color_1(self: Self) -> chromalib.Color:
        return chromalib.Color(red=1, green=0.5, blue=0)

    @pytest.fixture
    def color_2(self: Self) -> chromalib.Color:
        return chromalib.Color(red=0.1, green=0.2, blue=0.3)

    def test_addition(self: Self, color_1: chromalib.Color, color_2: chromalib.Color) -> None:
        color = color_1 + color_2
        assert color.rgb_float == pytest.approx((1.0, 0.7, 0.3))

    def test_subtraction(self: Self, color_1: chromalib.Color, color_2: chromalib.Color) -> None:
        color = color_1 - color_2
        assert color.rgb_float == pytest.approx((0.9, 0.3, 0.0))

    def test_multiplication(self: Self, color_1: chromalib.Color, color_2: chromalib.Color) -> None:
        color = color_1 * color_2
        assert color.rgb_float == pytest.approx((0.1, 0.1, 0.0))

    def test_division(self: Self, color_1: chromalib.Color, color_2: chromalib.Color) -> None:
        color = color_1 / color_2
        assert color.rgb_float == pytest.approx((1.0, 1.0, 0.0))
