from clldutils.path import Path
#from clld.tests.util import TestWithApp

import gelato

import pytest


@pytest.mark.parametrize(
    "method,path",
    [
        ('get_html', '/'),
        ('get_html', '/contributions'),
        ('get_html', '/parameters'),
        ('get_html', '/languages'),
        ('get_dt', '/contributions'),
        ('get_dt', '/parameters'),
        ('get_dt', '/languages'),
        ('get_dt', '/values'),
    ])
def test_pages(app, method, path):
    getattr(app, method)(path)
