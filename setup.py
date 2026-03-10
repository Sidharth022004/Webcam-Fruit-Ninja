"""Setup configuration for Fruit Ninja."""
from pathlib import Path
from setuptools import find_packages, setup

# Read long description from README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="webcam-fruit-ninja",
    version="1.0.0",
    author="tubakhxn",
    author_email="",
    description="A touchless Fruit Ninja experience using webcam and hand tracking",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/tubakhxn/ninja-fruit",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Games/Arcade",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        "mediapipe==0.10.14",
        "opencv-python==4.10.0.84",
        "numpy==1.26.4",
    ],
    extras_require={
        "dev": [
            "pyinstaller==6.3.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "fruit-ninja=src.main:main",
        ],
    },
    include_package_data=False,
    data_files=[
        ("share/webcam-fruit-ninja", ["assets/" + f for f in [
            "apple.png", "banana.png", "blueberries.png", "bomb.png",
            "cherries.png", "grapes.png", "kiwi.png", "lemon.png",
            "life.png", "mango.png", "melon.png", "orange.png",
            "peach.png", "pear.png", "pineapple.png", "splash.png",
            "strawberry.png", "watermelon.png",
        ]]),
    ],
)
