from greeter import farewell, greet


def test_greet_names_the_person():
    assert greet("Ada") == "Hello, Ada!"


def test_farewell_names_the_person():
    assert farewell("Ada") == "Goodbye, Ada!"
