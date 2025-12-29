from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="cartoon-recommender",   # lowercase, no spaces
    version="0.1.0",
    author="Happymore",
    packages=find_packages(),
    include_package_data=True,
    install_requires=requirements,
)
