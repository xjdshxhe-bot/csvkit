import setuptools 
from setuptools import Extension, setup 
setup( 
    name="csvkit", 
    version="1.0.0", 
    description="Fast CSV processing with C extensions", 
    ext_modules=[ 
        Extension( 
            "csvkit.engine", 
            sources=["csvkit/engine.c"], 
        ) 
    ], 
    packages=["csvkit"], 
    zip_safe=False, 
) 
