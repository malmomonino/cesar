from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="beta-blocker",
    version="0.1.0",
    author="malmomonino",
    description="Real-time face detection and blur privacy tool - Beta Blocker Prototype",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/malmomonino/cesar",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Video",
    ],
    python_requires=">=3.8",
    install_requires=[
        "opencv-python>=4.8.1.78",
        "mss>=9.0.1",
        "numpy>=1.24.3",
        "Pillow>=10.0.0",
    ],
    entry_points={
        "console_scripts": [
            "beta-blocker=beta_blocker:main",
        ],
    },
)
