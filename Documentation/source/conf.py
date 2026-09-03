# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Dailyverses for Nextcloud'
copyright = '2026, Theo Langstraat'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['myst_parser']

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_logo = '../../Documentation/source/Screenshots/logo-white.png'
html_show_sourcelink = False
html_favicon = '../../Documentation/source/Screenshots/Favicon.png'
html_show_sphinx = False
html_last_updated_fmt = '%b %d, %Y'
html_permalinks = False

import os
import sys

# Voeg de directory van conf.py toe aan sys.path
sys.path.insert(0, '/var/www/html/doc/source')

from releases import (
    author,
    release_dv_nc,
)

rst_epilog = """
.. |author| replace:: {author}
.. |release_dv_nc| replace:: {release_dv_nc}
""".format(author=author, release_dv_nc=release_dv_nc)
