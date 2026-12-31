# Licensed under an MIT style license - see LICENSE
from unittest.mock import patch

import pytest

from brew.table import Table


def test_notebook_table():
    table = Table([[1.25]], ['Value'], format='notebook')
    table.colformats = ['{:.1f}']
    table.footer = 'one\ntwo'
    html = str(table)
    assert '<th>Value</th>' in html
    assert '<td>1.2</td>' in html
    assert 'one<br/>two' in html

    formatters = pytest.importorskip('IPython.core.formatters')
    data, _ = formatters.DisplayFormatter().format(table)
    assert data['text/html'] == html
    with patch('IPython.display.display') as display:
        table.display()
        display.assert_called_once_with(table)


def test_notebook_escapes_text():
    table = Table([['a & b']], ['<label>'], format='notebook')
    table.footer = '<end>'
    html = str(table)
    assert '&lt;label&gt;' in html
    assert 'a &amp; b' in html
    assert '&lt;end&gt;' in html


@pytest.mark.parametrize('fmt', ['text', 'html', 'yaml'])
def test_printed_table(fmt, capsys):
    if fmt == 'yaml':
        pytest.importorskip('yaml')
    table = Table([[1]], ['Value'], format=fmt)
    table.display()
    assert capsys.readouterr().out == str(table) + '\n'
    assert table._repr_html_() is None
