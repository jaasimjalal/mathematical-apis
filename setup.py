from setuptools import setup, find_packages

setup(
    name="mathematical-apis",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0",
        "pydantic==2.5.0",
        "python-math==0.1", 
    ],
    python_requires=">=3.9",
)