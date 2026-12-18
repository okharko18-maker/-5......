"""Практична робота 5. Задача 5. Галерея.

Правила: student.md, розділ «Опис задач», задача 5.
Відкриті тести: pytest -k T05
Попередній перегляд у браузері: python preview.py НОМЕР_ВАРІАНТА
"""
import html
import re

FILE_NAME = re.compile(r"[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|gif|webp)", re.IGNORECASE)


def _check_image(image: dict) -> None:
    """Перевіряє одне зображення: спершу alt, потім ім'я файла."""
    file_name = image.get("file", "")
    alt = image.get("alt")
    if not isinstance(alt, str) or not alt.strip():
        raise ValueError(f"Немає опису (alt) для: {file_name}")
    if not isinstance(file_name, str) or not FILE_NAME.fullmatch(file_name):
        raise ValueError(f"Некоректне ім'я файлу: {file_name}")


def _build_photo(image: dict) -> str:
    """Повертає блок <div class="photo"> для одного зображення."""
    src = html.escape(f"img/{image['file']}")
    alt = html.escape(image["alt"])
    caption = html.escape(image.get("caption") or "")
    return (
        '    <div class="photo">\n'
        f'      <img src="{src}" alt="{alt}" loading="lazy">\n'
        f'      <p class="caption">{caption}</p>\n'
        "    </div>"
    )


def build_gallery(site: dict) -> str:
    """Повертає фрагмент HTML: галерея зображень з підписами для сайту, описаного словником site."""
    images = site.get("gallery")
    if not images:
        raise ValueError("Галерея порожня")
    for image in images:
        _check_image(image)
    photos = "\n".join(_build_photo(image) for image in images)
    return (
        '<article id="gallery">\n'
        "  <h2>Галерея</h2>\n"
        '  <div class="gallery">\n'
        f"{photos}\n"
        "  </div>\n"
        "</article>"
    )