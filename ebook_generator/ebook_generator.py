import os
import docx
import PyPDF2
from ebooklib import epub
from PIL import Image

def get_text_from_txt(file_path):
    """Extracts text from a .txt file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def get_text_from_docx(file_path):
    """Extracts text from a .docx file."""
    doc = docx.Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def get_text_from_pdf(file_path):
    """Extracts text from a .pdf file."""
    text = ""
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text()
    return text

def create_ebook(title, author, text_content, cover_image_path, output_path, css_path='style.css'):
    """Creates an EPUB ebook."""
    book = epub.EpubBook()

    # Set metadata
    book.set_identifier('id123456')
    book.set_title(title)
    book.set_language('de')
    book.add_author(author)

    # Add cover image
    with open(cover_image_path, 'rb') as f:
        cover_image = f.read()
    book.set_cover('cover.jpg', cover_image, create_page=True)

    # Define CSS style
    try:
        with open(css_path, 'r', encoding='utf-8') as f:
            style = f.read()
    except FileNotFoundError:
        style = "body { font-family: sans-serif; }" # Default fallback

    default_css = epub.EpubItem(uid="style_default", file_name="style/default.css", media_type="text/css", content=style)
    book.add_item(default_css)

    # Split content into chapters
    chapters_text = text_content.split('\n---\n')

    book.toc = []
    book.spine = ['cover', 'nav']

    for i, chapter_text in enumerate(chapters_text):
        chapter_title = f"Chapter {i+1}"
        file_name = f'chap_{i+1}.xhtml'

        # Create chapter
        chapter = epub.EpubHtml(title=chapter_title, file_name=file_name, lang='de')

        # Add paragraphs with ornaments
        paragraphs = chapter_text.strip().split('\n\n')
        html_content = f'<h1>{chapter_title}</h1>'
        for para in paragraphs:
            html_content += f'<p>{para}</p>'

        # Add a random ornament at the end of the chapter
        import random
        ornaments = ['❦', '❧', '☙', '✾', '✿', '❀', '❁', '❂', '❃', '⚜']
        random_ornament = random.choice(ornaments)
        html_content += f'<div class="ornament">{random_ornament}</div>'

        chapter.content = html_content
        chapter.add_item(default_css)
        book.add_item(chapter)

        # Add to TOC and spine
        book.toc.append(epub.Link(file_name, chapter_title, f'chap_{i+1}'))
        book.spine.append(chapter)

    # Add default NCX and Nav file
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # Create epub file
    epub.write_epub(output_path, book, {})

def process_and_create_ebook(content_file, cover_image, output_file, title, author, css_file):
    """Processes input files and calls the create_ebook function."""
    # Determine file type and extract text
    text = ""
    if content_file.endswith('.txt'):
        text = get_text_from_txt(content_file)
    elif content_file.endswith('.docx'):
        text = get_text_from_docx(content_file)
    elif content_file.endswith('.pdf'):
        text = get_text_from_pdf(content_file)
    else:
        raise ValueError("Unsupported file format. Please use .txt, .docx, or .pdf.")

    if not os.path.exists(cover_image):
        raise FileNotFoundError(f"Cover image not found at {cover_image}")

    if not os.path.exists(css_file):
        print(f"CSS file not found at {css_file}, using default style.")

    create_ebook(title, author, text, cover_image, output_file, css_file)

if __name__ == '__main__':
    # This block is for command-line usage if needed, but the primary interface is now the GUI.
    import argparse
    parser = argparse.ArgumentParser(description="Ebook Generator")
    parser.add_argument("content_file", help="Path to the content file (.txt, .docx, .pdf)")
    parser.add_argument("cover_image", help="Path to the cover image")
    parser.add_argument("-o", "--output", dest="output_file", default="ebook.epub", help="Output file name")
    parser.add_argument("-t", "--title", dest="title", default="My Ebook", help="Ebook title")
    parser.add_argument("-a", "--author", dest="author", default="Unknown Author", help="Ebook author")
    parser.add_argument("-s", "--style", dest="css_file", default="style.css", help="Path to the CSS style file")

    args = parser.parse_args()

    try:
        process_and_create_ebook(args.content_file, args.cover_image, args.output_file, args.title, args.author, args.css_file)
        print(f"Ebook '{args.output_file}' created successfully.")
    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")
