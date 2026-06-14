from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.core.exceptions import (
    ConflictException,
    UnauthorizedException,
    NotFoundException,
)
from app.schemas.user import UserRegister, UserLogin, TokenResponse, UserResponse


class AuthService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def register(self, data: UserRegister) -> UserResponse:
        # Check if email already exists
        existing = await self.repo.get_by_email(data.email)
        if existing:
            raise ConflictException("Email already registered")

        # Hash password and create user
        hashed = hash_password(data.password)
        user = await self.repo.create(
            full_name=data.full_name,
            email=data.email,
            hashed_password=hashed,
        )
        return UserResponse.model_validate(user)

    async def login(self, data: UserLogin) -> TokenResponse:
        # Check user exists
        user = await self.repo.get_by_email(data.email)
        if not user:
            raise UnauthorizedException("Invalid email or password")

        # Verify password
        if not verify_password(data.password, user.hashed_password):
            raise UnauthorizedException("Invalid email or password")

        # Generate tokens
        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    async def refresh(self, refresh_token: str) -> TokenResponse:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise UnauthorizedException("Invalid refresh token")

        user_id = payload.get("sub")
        user = await self.repo.get_by_id(int(user_id))
        if not user:
            raise NotFoundException("User not found")

        access_token = create_access_token({"sub": str(user.id)})
        new_refresh_token = create_refresh_token({"sub": str(user.id)})

        return TokenResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
        )

    async def get_current_user(self, token: str) -> UserResponse:
        payload = decode_token(token)
        if not payload or payload.get("type") != "access":
            raise UnauthorizedException("Invalid access token")

        user_id = payload.get("sub")
        user = await self.repo.get_by_id(int(user_id))
        if not user:
            raise NotFoundException("User not found")

        return UserResponse.model_validate(user)