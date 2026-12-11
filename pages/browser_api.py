"""Ubah input formulir browser menjadi argumen operasi Python."""

from io import BytesIO

from crypto_operations import compare, decode, encode


def process(mode, fields):
    cover = fields.get("cover_image")
    stego = fields.get("stego_image")
    cover_file = BytesIO(cover) if cover is not None else None
    stego_file = BytesIO(stego) if stego is not None else None
    secret_key = fields.get("secret_key", "")

    if mode == "encode":
        return encode(
            fields.get("plaintext", ""),
            secret_key,
            fields.get("algorithm", "modified"),
            cover_file,
        )
    if mode == "decode":
        return decode(secret_key, stego_file)
    if mode == "compare":
        return compare(cover_file, stego_file)
    raise ValueError(f"Mode tidak dikenali: {mode}")
