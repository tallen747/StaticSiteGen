import unittest

from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    # def test_eq(self):
    #     node = HTMLNode("This is an HTML node", "Some value", None, {"class": "my-class"})
    #     node2 = HTMLNode("This is an HTML node", "Some value", None, {"class": "my-class"})
    #     self.assertEqual(node, node2)

    # def test_neq(self):
    #     node = HTMLNode("This is an HTML node", "Some value", None, {"class": "my-class"})
    #     node2 = HTMLNode("This is an HTML node", "Some value", None, {"class": "my-other-class"})
    #     self.assertNotEqual(node, node2)

    def test_props_to_html(self):
        node = HTMLNode("This is an HTML node", "Some value", None, {"class": "my-class", "id": "my-id"})
        self.assertEqual(node.props_to_html(), ' class="my-class" id="my-id"')

    def test_props_to_html_none(self):
        node = HTMLNode("This is an HTML node", "Some value", None, None)
        self.assertEqual(node.props_to_html(), '')

    def test_props_to_html_empty(self):
        node = HTMLNode("This is an HTML node", "Some value", None, {})
        self.assertEqual(node.props_to_html(), '')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "This is a paragraph", {"class": "my-class"})
        self.assertEqual(node.to_html(), '<p class="my-class">This is a paragraph</p>')

if __name__ == "__main__":
    unittest.main()