"""Unit tests for core security functions — no database required."""

import pytest
from jose import JWTError

from app.core.security import (
    create_access_token,
    decode_access_token,
    generate_refresh_token,
    hash_password,
    verify_password,
)


def test_hash_password_produces_bcrypt_hash() -> None:
    h = hash_password("supersecret123")
    assert h.startswith("$2b$12$")


def test_verify_password_correct() -> None:
    h = hash_password("supersecret123")
    assert verify_password("supersecret123", h) is True


def test_verify_password_wrong_password() -> None:
    h = hash_password("supersecret123")
    assert verify_password("wrongpassword", h) is False


def test_verify_password_invalid_hash_returns_false() -> None:
    assert verify_password("password", "not-a-valid-hash") is False


def test_jwt_roundtrip() -> None:
    token = create_access_token("user-id-123")
    payload = decode_access_token(token)
    assert payload["sub"] == "user-id-123"
    assert payload["type"] == "access"


def test_jwt_decode_invalid_token_raises() -> None:
    with pytest.raises(JWTError):
        decode_access_token("not.a.valid.jwt")


def test_generate_refresh_token_returns_three_tuple() -> None:
    raw, hashed, expires = generate_refresh_token()
    assert len(raw) > 20
    assert len(hashed) == 64  # SHA-256 hex digest
    assert hashed != raw
