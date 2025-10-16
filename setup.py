from setuptools import setup, find_packages

setup(
    name="emergentintegrations",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi",
        "aiohttp"
    ],
    python_requires=">=3.8",
)

