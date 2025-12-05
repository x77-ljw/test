from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
import os

# AES-256-CBC加密配置
BLOCK_SIZE = 16  # AES块大小固定16字节
SALT_SIZE = 16  # 盐值大小
ITERATIONS = 10000  # 密钥派生迭代次数


def derive_key(password, salt):
    """从密码派生AES密钥（256位）"""
    return PBKDF2(password, salt, dkLen=32, count=ITERATIONS)


def encrypt_file(input_path, output_path, password):
    """加密文件"""
    # 生成盐值和初始化向量
    salt = get_random_bytes(SALT_SIZE)
    iv = get_random_bytes(BLOCK_SIZE)

    # 派生密钥
    key = derive_key(password, salt)

    # 创建AES加密器
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # 读取文件内容并填充（PKCS7填充）
    with open(input_path, "rb") as f:
        data = f.read()
    padding = BLOCK_SIZE - (len(data) % BLOCK_SIZE)
    data += bytes([padding]) * padding

    # 加密数据
    encrypted_data = cipher.encrypt(data)

    # 保存加密文件（盐值+IV+密文）
    with open(output_path, "wb") as f:
        f.write(salt + iv + encrypted_data)

    print(f"文件加密完成！加密文件已保存至：{output_path}")


if __name__ == "__main__":
    # 配置路径和密码
    input_file = "/Users/kyeomun/Desktop/employee_info.xlsx"  # 原始敏感文件
    output_file = "/Users/kyeomun/Desktop/employee_info_encrypted.aes"  # 加密后文件
    password = "DataSec@2024"  # 加密密码

    encrypt_file(input_file, output_file, password)