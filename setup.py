from setuptools import setup, find_packages

setup(
    name='adaptive_optics_gym',
    version='0.0.1',
    packages=find_packages(),
    install_requires=[
        'gymnasium',
        'hcipy',
        'matplotlib',
        'numpy',
    ],
    python_requires='>=3.8',
)
