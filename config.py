import os
import secrets
from pathlib import Path

# JWT 签名密钥：每台部署独立随机生成，持久化在 data/ 卷中（容器重建后不变）
# 可通过环境变量 QRONOS_JWT_SECRET 显式指定
JWT_SECRET_FILE = Path(__file__).resolve().parent / 'data' / 'jwt_secret.key'


def _load_or_create_secret_key() -> str:
    env_key = os.environ.get('QRONOS_JWT_SECRET', '').strip()
    if env_key:
        return env_key
    if JWT_SECRET_FILE.exists():
        key = JWT_SECRET_FILE.read_text(encoding='utf-8').strip()
        if key:
            return key
    key = secrets.token_urlsafe(64)
    JWT_SECRET_FILE.parent.mkdir(parents=True, exist_ok=True)
    JWT_SECRET_FILE.write_text(key, encoding='utf-8')
    os.chmod(JWT_SECRET_FILE, 0o600)
    return key


# === 配置 ===
SECRET_KEY = _load_or_create_secret_key()
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # 30分钟有效期
TOKEN_REFRESH_THRESHOLD_MINUTES = 10  # Token刷新阈值（分钟），当token剩余时间少于此值时才刷新
MAX_DEVICES_PER_USER = 5  # 设备数量限制，最多允许 5 台设备登录系统
