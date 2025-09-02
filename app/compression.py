
import zlib
import logging

def compress_data(data: bytes, level: int = 9) -> bytes:
    """
    Compresses the given data using zlib.
    Args:
        data (bytes): Data to compress.
        level (int): Compression level (1-9).
    Returns:
        bytes: Compressed data.
    """
    logging.debug(f"Compressing data of size {len(data)} bytes with level {level}.")
    return zlib.compress(data, level)

def decompress_data(data: bytes) -> bytes:
    """
    Decompresses the given data using zlib.
    Args:
        data (bytes): Compressed data.
    Returns:
        bytes: Decompressed data.
    """
    logging.debug(f"Decompressing data of size {len(data)} bytes.")
    return zlib.decompress(data)
