from typing import List

def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> List[str]:
    """
    Splits text into overlapping chunks.

    Args:
        text (str): Full document text
        chunk_size (int): Number of words per chunk
        overlap (int): Number of overlapping words

    Returns:
        List[str]: List of text chunks
    """

    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))
        start = end - overlap

        if start < 0:
            start = 0

    return chunks
