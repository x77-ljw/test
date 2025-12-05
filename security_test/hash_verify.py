import hashlib


def calculate_sha256(file_path):
    """计算文件SHA-256哈希值"""
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()


def verify_hash(file_path, hash_file_path):
    """验证文件哈希值"""
    # 计算文件哈希值
    file_hash = calculate_sha256(file_path)
    # 读取预期哈希值
    with open(hash_file_path, "r") as f:
        expected_hash = f.read().split()[0]  # 提取哈希值部分

    print(f"文件实际SHA-256哈希值：{file_hash}")
    print(f"预期SHA-256哈希值：{expected_hash}")

    if file_hash == expected_hash:
        print("✅ 哈希值一致，文件未被篡改！")
    else:
        print("❌ 哈希值不一致，文件可能被篡改！")


if __name__ == "__main__":
    file_path = "/Users/kyeomun/ssl-lab/testp.jpg"
    hash_file_path = "/Users/kyeomun/ssl-lab/test_sha256.txt"
    verify_hash(file_path, hash_file_path)