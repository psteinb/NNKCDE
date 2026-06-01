from setuptools import setup

#import numpy as np

with open("README.md", "r") as f:
    README_TEXT = f.read()

setup(name="nnkcde",
      version="0.3",
      license="MIT",
      description="Fits nearest neighbor kernel conditional density estimates",
      long_description = README_TEXT,
      long_description_content_type='text/markdown; variant=GFM',
      author           = "Taylor Pospisil",
      author_email     = "tpospisi@andrew.cmu.edu",
      maintainer       = "tpospisi@andrew.cmu.edu",
      url="https://github.com/tpospisi/nnkcde/python",
       classifiers = ["License :: OSI Approved :: MIT License",
                      "Topic :: Scientific/Engineering :: Artificial Intelligence",
                      "Programming Language :: Python :: 3.8",
                      "Programming Language :: Python :: 3.9",
                      "Programming Language :: Python :: 3.10",
                      "Programming Language :: Python :: 3.11",
                      "Programming Language :: Python :: 3.12"],
      keywords = ["conditional density estimation", "nearest neigbhor"],
      package_dir={"": "src"},
      packages=["nnkcde"],
       python_requires=">=3.8",
      install_requires=["numpy", "scipy", "scikit-learn", "statsmodels"],
      setup_requires=["pytest-runner"],
      tests_require=["pytest"],
      zip_safe=False,
      include_package_data=True,
)
