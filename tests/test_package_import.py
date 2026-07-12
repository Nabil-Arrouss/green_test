def test_package_import():
    import green_test
    assert hasattr(green_test, "__name__")
