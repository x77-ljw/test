import pandas as pd
import re


def verify_de_identify(file_path):
    df = pd.read_excel(file_path)
    print("去标识化结果验证报告：\n")
    valid_count = 0

    for idx, row in df.iterrows():
        is_valid = True
        print(f"第{idx + 1}条数据：")

        # 验证姓名：至少1个汉字+1个*（或纯汉字，处理无效姓名）
        if not (re.match(r"^[\u4e00-\u9fa5]\*+$", str(row["姓名"])) or re.match(r"^[\u4e00-\u9fa5]{2,8}$",
                                                                                str(row["姓名"]))):
            print(f"  姓名脱敏失败：{row['姓名']}")
            is_valid = False

        # 验证身份证号：6位数字+8个*+4位数字（或原非法格式）
        if re.match(r"^\d{17}[\dXx]$", str(row["身份证号"]).replace("********", "")):
            if not re.match(r"^\d{6}\*{8}\d{4}$", str(row["身份证号"])):
                print(f"  身份证号脱敏失败：{row['身份证号']}")
                is_valid = False

        # 验证手机号：3位数字+4个*+4位数字（或原非法格式）
        if re.match(r"^1[345789]\d{9}$", str(row["手机号"]).replace("****", "")):
            if not re.match(r"^\d{3}\*{4}\d{4}$", str(row["手机号"])):
                print(f"  手机号脱敏失败：{row['手机号']}")
                is_valid = False

        # 验证邮箱：2个字符+4个*+@+域名（或原非法格式）
        if re.match(r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+$", str(row["邮箱"]).replace("****", "")):
            if not re.match(r"^[a-zA-Z0-9_-]{2}\*{4}@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+$", str(row["邮箱"])):
                print(f"  邮箱脱敏失败：{row['邮箱']}")
                is_valid = False

        if is_valid:
            valid_count += 1
            print("  脱敏合规")
        print("-" * 50)

    print(f"\n总验证数据：{len(df)}条，合规数据：{valid_count}条，合规率：{valid_count / len(df) * 100:.2f}%")


if __name__ == "__main__":
    verify_file = "/Users/kyeomun/Desktop/user_deidentified.xlsx"
    verify_de_identify(verify_file)