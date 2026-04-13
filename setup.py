from setuptools import find_packages, setup


setup(
    name="tool-generator-anvio",
    version="0.1.0",
    description="Generate Galaxy tool wrappers for the anvi'o tool suite.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    license="MIT",
    author="Blankenberg Lab",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.9",
    install_requires=["jinja2"],
    extras_require={
        "test": ["pytest"],
        "dev": ["pytest"],
    },
    entry_points={
        "console_scripts": [
            "tool-generator-anvio=tool_generator_anvio.generator:main",
        ],
    },
)
