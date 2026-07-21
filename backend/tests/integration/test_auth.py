"""Integration tests for auth endpoints."""

import pytest
from httpx import AsyncClient

# All tests share the session-scoped event loop to match the DB engine/fixtures
pytestmark = pytest.mark.asyncio(loop_scope="session")


async def test_register_success(client: AsyncClient) -> None:
    resp = await client.post(
        "/api/v1/auth/register",
        json={"display_name": "Alice", "email": "alice@example.com", "password": "supersecret123"},
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["token_type"] == "bearer"
    assert "access_token" in body
    assert "refresh_token" in resp.cookies


async def test_register_duplicate_email_returns_409(client: AsyncClient) -> None:
    payload = {"display_name": "Bob", "email": "bob@example.com", "password": "supersecret123"}
    first = await client.post("/api/v1/auth/register", json=payload)
    assert first.status_code == 201
    second = await client.post("/api/v1/auth/register", json=payload)
    assert second.status_code == 409


async def test_register_short_password_returns_422(client: AsyncClient) -> None:
    resp = await client.post(
        "/api/v1/auth/register",
        json={"display_name": "Charlie", "email": "charlie@example.com", "password": "short"},
    )
    assert resp.status_code == 422


async def test_login_success(client: AsyncClient) -> None:
    await client.post(
        "/api/v1/auth/register",
        json={"display_name": "Dave", "email": "dave@example.com", "password": "supersecret123"},
    )
    resp = await client.post(
        "/api/v1/auth/login",
        json={"email": "dave@example.com", "password": "supersecret123"},
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


async def test_login_wrong_password_returns_401(client: AsyncClient) -> None:
    await client.post(
        "/api/v1/auth/register",
        json={"display_name": "Eve", "email": "eve@example.com", "password": "supersecret123"},
    )
    resp = await client.post(
        "/api/v1/auth/login",
        json={"email": "eve@example.com", "password": "wrongpassword"},
    )
    assert resp.status_code == 401


async def test_me_without_token_returns_401(client: AsyncClient) -> None:
    resp = await client.get("/api/v1/auth/me")
    assert resp.status_code in (401, 403)


async def test_me_with_valid_token(client: AsyncClient) -> None:
    reg = await client.post(
        "/api/v1/auth/register",
        json={"display_name": "Frank", "email": "frank@example.com", "password": "supersecret123"},
    )
    token = reg.json()["access_token"]
    resp = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.json()["email"] == "frank@example.com"
