from setuptools import setup, find_packages

setup(
    name="taskrunner",
    version="0.3.0",
    description="A simple task runner library",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[],
    extras_require={
        "dev": ["pytest>=7.0.0", "pytest-cov>=3.0.0"],
    },
)

