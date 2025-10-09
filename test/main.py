import unittest
from src.main import tag_german_text
import os


class TestMain(unittest.TestCase):
    """Unit tests for the tag_german_text function."""

    def test_spec(self):
        """Example from the specification."""
        # arrange
        input_text = (
            "„Übertreib es nicht“, sagte Keiko scharf. „Der Glanz ist nicht perfekt.“"
        )
        expected = '"<pos class="verb">Übertreib</pos><pos class="pron">es</pos>",<pos class="verb">sagte</pos><pos class="nom">Keiko</pos><pos class="adv">scharf</pos>."<pos class="nom">Der Glanz</pos><pos class="aux">ist</pos><pos class="adv">perfekt</pos>."'

        # act
        actual = tag_german_text(input_text)

        # assert
        self.assertEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()
