from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.security import (
    create_access_token,
    generate_refresh_token,
    hash_password,
    hash_refresh_token,
    verify_password,
)
from app.models.auth import RefreshToken
from app.models.user import User
from app.schemas.auth import RegisterRequest

# Pre-computed dummy hash used to preserve constant-time verification
# when the user does not exist. Computed once at module load.
_DUMMY_HASH: str = hash_password("__timing_guard_placeholder__")


class RegistrationDisabledError(Exception):
    pass


class EmailAlreadyRegisteredError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class InvalidRefreshTokenError(Exception):
    pass


async def register_user(db: AsyncSession, request: RegisterRequest) -> User:
    if not settings.ALLOW_REGISTRATION:
        raise RegistrationDisabledError

    result = await db.execute(select(User).where(User.email == request.email))
    if result.scalar_one_or_none() is not None:
        raise EmailAlreadyRegisteredError

    user = User(
        email=request.email,
        display_name=request.display_name,
        password_hash=hash_password(request.password),
    )
    db.add(user)
    await db.flush()  # get user.id without committing
    return user


async def authenticate_user(db: AsyncSession, email: str, password: str) -> User:
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()

    # Always run verify_password even when user is None to avoid timing attacks.
    # The dummy hash is a real bcrypt digest so it takes the same wall time.
    candidate_hash = user.password_hash if (user and user.password_hash) else _DUMMY_HASH
    valid = verify_password(password, candidate_hash)

    if not valid or user is None or user.password_hash is None:
        raise InvalidCredentialsError

    return user


async def create_session(db: AsyncSession, user: User) -> tuple[str, str]:
    """Returns (access_token, raw_refresh_token). Caller must commit."""
    raw, hashed, expires_at = generate_refresh_token()

    token = RefreshToken(
        user_id=user.id,
        token_hash=hashed,
        expires_at=expires_at,
    )
    db.add(token)

    access_token = create_access_token(str(user.id))
    return access_token, raw


async def refresh_session(db: AsyncSession, raw_refresh_token: str) -> tuple[str, str]:
    """Validate the raw token, rotate it, return (new_access_token, new_raw_refresh_token)."""
    token_hash = hash_refresh_token(raw_refresh_token)

    result = await db.execute(
        select(RefreshToken).where(RefreshToken.token_hash == token_hash)
    )
    token = result.scalar_one_or_none()

    now = datetime.now(UTC)
    if (
        token is None
        or token.revoked_at is not None
        or token.expires_at.replace(tzinfo=UTC) < now
    ):
        raise InvalidRefreshTokenError

    # Revoke old token (rotation)
    token.revoked_at = now

    # Issue new session
    raw, new_hashed, expires_at = generate_refresh_token()
    new_token = RefreshToken(
        user_id=token.user_id,
        token_hash=new_hashed,
        expires_at=expires_at,
    )
    db.add(new_token)

    access_token = create_access_token(str(token.user_id))
    return access_token, raw


async def revoke_session(db: AsyncSession, raw_refresh_token: str) -> None:
    """Revoke the refresh token. Silent no-op if token not found."""
    token_hash = hash_refresh_token(raw_refresh_token)

    result = await db.execute(
        select(RefreshToken).where(RefreshToken.token_hash == token_hash)
    )
    token = result.scalar_one_or_none()

    if token and token.revoked_at is None:
        token.revoked_at = datetime.now(UTC)
