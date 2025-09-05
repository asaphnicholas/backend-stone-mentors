# from fastapi import Depends, HTTPException, status
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# from sqlalchemy.orm import Session

# from db.session import get_db
# from api.v1.services.auth_service import AuthService
# from api.v1.schemas.auth_schema import UserResponse

# security = HTTPBearer()

# async def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(security),
#     db: Session = Depends(get_db)
# # ) -> UserResponse:
#     """
#     Dependência para obter o usuário autenticado.
    
#     Args:
#         credentials: Credenciais JWT do header Authorization
#         db: Sessão do banco de dados
    
#     Returns:
#         UserResponse: Dados do usuário autenticado
    
#     Raises:
#         HTTPException: Se o token for inválido ou o usuário não existir
#     """
#     try:
#         user = AuthService.get_current_user(db, credentials.credentials)
#         return UserResponse.from_orm_user(user)
#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Token inválido",
#             headers={"WWW-Authenticate": "Bearer"},
#         ) 