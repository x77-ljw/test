import pandas as pd
import re


def detect_sensitive_data(file_path):
    # 读取采集数据
    df = pd.read_excel(file_path)
    print("敏感数据识别结果：\n")

    # 身份证号正则（支持最后一位X）
    id_card_pattern = r"^\d{17}[\dXx]$"
    # 手机号正则（11位数字，以13/14/15/17/18/19开头）
    phone_pattern = r"^1[345789]\d{9}$"
    # 邮箱正则
    email_pattern = r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+$"

    # 逐行检测
    for idx, row in df.iterrows():
        print(f"第{idx + 1}条数据：")
        # 检测身份证号
        if not re.match(id_card_pattern, str(row["身份证号"])):
            print(f"  警告：身份证号{row['身份证号']}格式非法")
        else:
            print(f"  身份证号：敏感数据（格式合法）")
        # 检测手机号
        if not re.match(phone_pattern, str(row["手机号"])):
            print(f"  警告：手机号{row['手机号']}格式非法")
        else:
            print(f"  手机号：敏感数据（格式合法）")
        # 检测邮箱
        if not re.match(email_pattern, str(row["邮箱"])):
            print(f"  警告：邮箱{row['邮箱']}格式非法")
        else:
            print(f"  邮箱：敏感数据（格式合法）")
        print("-" * 50)


if __name__ == "__main__":
    input_file = "/Users/kyeomun/Desktop/user_collection.xlsx"
    detect_sensitive_data(input_file)