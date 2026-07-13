from src.parser import parse_category, parse_listing, parse_price, parse_rating

LISTING_HTML = """
<article class="product_pod">
  <div class="image_container">
    <a href="a-light-in-the-attic_1000/index.html">
      <img src="../media/cache/thumb.jpg" class="thumbnail" />
    </a>
  </div>
  <p class="star-rating Three"></p>
  <h3><a href="a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light ...</a></h3>
  <div class="product_price">
    <p class="price_color">£51.77</p>
    <p class="instock availability">In stock</p>
  </div>
</article>
"""

DETAIL_HTML = """
<ul class="breadcrumb">
  <li><a href="/">Home</a></li>
  <li><a href="/catalogue/category/books_1/index.html">Books</a></li>
  <li><a href="/catalogue/category/books/poetry_23/index.html">Poetry</a></li>
  <li class="active">A Light in the Attic</li>
</ul>
"""


def test_parse_price_strips_currency_symbol():
    assert parse_price("£51.77") == 51.77


def test_parse_rating_maps_word_to_int_when_present():
    assert parse_rating("star-rating Three") == 3


def test_parse_rating_returns_zero_when_absent():
    assert parse_rating("star-rating") == 0


def test_parse_listing_extracts_book_fields():
    books = parse_listing(LISTING_HTML, "https://books.toscrape.com/catalogue/page-1.html")
    assert len(books) == 1
    book = books[0]
    assert book["title"] == "A Light in the Attic"
    assert book["price"] == 51.77
    assert book["rating"] == 3
    assert book["availability"] == "In stock"
    assert book["url"].endswith("a-light-in-the-attic_1000/index.html")


def test_parse_category_reads_breadcrumb():
    assert parse_category(DETAIL_HTML) == "Poetry"
