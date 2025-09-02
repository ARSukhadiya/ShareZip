
import pytest
from app.compression import compress_data, decompress_data

def test_compression_decompression():
    original_data = b"This is a test string for compression."
    compressed_data = compress_data(original_data)
    decompressed_data = decompress_data(compressed_data)
    assert original_data == decompressed_data
    assert len(compressed_data) < len(original_data)

def test_empty_data():
    data = b""
    compressed = compress_data(data)
    decompressed = decompress_data(compressed)
    assert decompressed == data

def test_large_data():
    data = b"A" * 1000000
    compressed = compress_data(data)
    decompressed = decompress_data(compressed)
    assert decompressed == data
    assert len(compressed) < len(data)

def test_invalid_decompression():
    with pytest.raises(Exception):
        decompress_data(b"not a valid compressed stream")
