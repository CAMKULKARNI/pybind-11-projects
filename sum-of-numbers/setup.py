from setuptools import setup, Extension
import pybind11

ext_modules = [
    Extension(
        "example",  # Module name
        ["main.cpp"],  # Source files
        include_dirs=[pybind11.get_include()],  # Include pybind11 headers
        language="c++",  # Specify C++ as the language
        extra_compile_args=['-fopenmp'],
        extra_link_args=['-fopenmp'],
    )
]

setup(
    name="example",
    version="0.1",
    ext_modules=ext_modules,
)