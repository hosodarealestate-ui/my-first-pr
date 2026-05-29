# hello.py のテスト

from hello import greet

def test_greet_returns_greeting():
    """greet関数が正しい挨拶を返すか確認"""
    result = greet("太郎")
    assert result == "こんにちは、太郎さん！"

def test_greet_with_different_name():
    """別の名前でも正しく動くか確認"""
    result = greet("花子")
    assert result == "こんにちは、花子さん！"

def test_greet_returns_string():
    """戻り値が文字列かどうか確認"""
    result = greet("テスト")
    assert isinstance(result, str)
