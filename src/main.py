from textnode import TextNode, TextType

def main():
    new_link = TextType.LINK
    new_node = TextNode("This is some anchor text", new_link, "https://www.boot.dev")
    print(new_node)

main()