import importlib


def test_package_import_does_not_require_anvio():
    package = importlib.import_module("tool_generator_anvio")

    assert package.ANVIO_VERSION == "8"


def test_generator_import_does_not_require_anvio():
    generator = importlib.import_module("tool_generator_anvio.generator")

    assert generator.DEFAULT_PARAMETER is generator.Parameter
