from setuptools import setup, Extension
from Cython.Build import cythonize

import numpy

import os

if os.name == 'nt':
    extra_compile_args = ["/fp:fast"]
else:
    extra_compile_args = ["-ffast-math"]

extensions = [
    Extension(
        "mst.mst",
        ["mst/mst.pyx"],
        include_dirs=[numpy.get_include(), '.'],
        extra_compile_args=extra_compile_args
    ),
    Extension(
        "rng.rng",
        ["rng/rng.pyx"],
        include_dirs=[numpy.get_include(), '.'],
        extra_compile_args=extra_compile_args
    ),
    Extension(
        "rng.fst.fstree",
        ["rng/fst/fstree.pyx"],
        include_dirs=[numpy.get_include(), '.'],
        extra_compile_args=extra_compile_args
    )
]

setup(
    name='hdbscan_python',
    ext_modules=cythonize(extensions, include_path = [numpy.get_include(), '.'], annotate=True)
)
