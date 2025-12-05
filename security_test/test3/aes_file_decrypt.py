from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import os

BLOCK_SIZE = 16
SALT_SIZE = 16
ITERATIONS = 10000


def derive_key(password, salt):
    return PBKDF2(password, salt, dkLen=32, count=ITERATIONS)


def decrypt_file(input_path, output_path, password):
    """解密文件"""
    # 读取加密文件（盐值+IV+密文）
    with open(input_path, "rb") as f:
        salt = f.read(SALT_SIZE)
        iv = f.read(BLOCK_SIZE)
        encrypted_data = f.read()

    # 派生密钥
    key = derive_key(password, salt)

    # 创建AES解密器
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # 解密并去除填充
    decrypted_data = cipher.decrypt(encrypted_data)
    padding = decrypted_data[-1]
    decrypted_data = decrypted_data[:-padding]

    # 保存解密文件
    with open(output_path, "wb") as f:
        f.write(decrypted_data)

    print(f"文件解密完成！解密文件已保存至：{output_path}")


if __name__ == "__main__":
    input_file = "/Users/kyeomun/Desktop/employee_info_encrypted.aes"
    output_file = "/Users/kyeomun/Desktop/employee_info_decrypted.xlsx"
    password = "DataSec@2024"

    try:
        decrypt_file(input_file, output_file, password)
    except Exception as e:
        print(f"解密失败：{str(e)}（可能是密码错误或文件损坏）")