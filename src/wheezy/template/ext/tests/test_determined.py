import unittest

from wheezy.template.ext.determined import DeterminedExtension


class DeterminedTestCase(unittest.TestCase):
    """Test the ``DeterminedExtension``."""

    def setUp(self) -> None:
        self.preprocess = DeterminedExtension(
            known_calls=["path_for", "_"]
        ).preprocessors[0]

    def test_determined(self) -> None:
        """Substitute determinded expressions for known calls to
        preprocessor calls.
        """
        assert """\
            #ctx['_']('Name:')
            #ctx['path_for']('default')
            #ctx['path_for']('static', path='/static/css/site.css')
        """ == self.preprocess(
            """\
            @_('Name:')
            @path_for('default')
            @path_for('static', path='/static/css/site.css')
        """
        )

    def test_undetermined(self) -> None:
        """Calls that are not determined left unchanged."""
        assert """\
            @path_for('item', id=id)
            @model.username.label(_('Username: '))
        """ == self.preprocess(
            """\
            @path_for('item', id=id)
            @model.username.label(_('Username: '))
        """
        )


class HelpersTestCase(unittest.TestCase):
    def test_helpers(self) -> None:
        from wheezy.template.ext.determined import (
            determined,
            parse_params,
            str_or_int,
        )

        assert not determined("1, a=b.c")
        assert not determined("a.b")
        assert parse_params("x, lang='en'") == (["x"], {"lang": "'en'"})
        assert parse_params("a=1") == ([], {"a": "1"})
        assert str_or_int("100") and not str_or_int("a.b")
