from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="currency-exchange-api",
    version="1.0.0",
    author="RSK World",
    author_email="help@rskworld.in",
    description="A Flask-based Currency Exchange Rate API with real-time conversion and historical data",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/rskworld/currency-exchange-api",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Flask>=2.0.0",
        "requests>=2.25.0",
        "python-dotenv>=0.19.0",
        "gunicorn>=20.0.0",
        "python-dateutil>=2.8.0",
        "cachetools>=5.0.0",
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Framework :: Flask",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Office/Business :: Financial",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "currency-api=app:create_app",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/rskworld/currency-exchange-api/issues",
        "Source": "https://github.com/rskworld/currency-exchange-api",
        "Documentation": "https://github.com/rskworld/currency-exchange-api#readme",
    },
)
