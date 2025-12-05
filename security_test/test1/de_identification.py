import pandas as pd
import re


def de_identify(file_path, output_path):
    df = pd.read_excel(file_path)

    # 1. 姓名去标识化：保留姓，名用*替换（如“张*”“李**”）
    df["姓名"] = df["姓名"].apply(lambda x: x[0] + "*" * (len(x) - 1) if len(x) >= 2 else x)

    # 2. 身份证号去标识化：保留前6位+后4位，中间8位用*替换
    df["身份证号"] = df["身份证号"].astype(str).apply(
        lambda x: x[:6] + "********" + x[-4:] if re.match(r"^\d{17}[\dXx]$", x) else x
    )

    # 3. 手机号去标识化：保留前3位+后4位，中间4位用*替换
    df["手机号"] = df["手机号"].astype(str).apply(
        lambda x: x[:3] + "****" + x[-4:] if re.match(r"^1[345789]\d{9}$", x) else x
    )

    # 4. 邮箱去标识化：隐藏@前的中间字符（如“zh***ang@xxx.com”）
    df["邮箱"] = df["邮箱"].apply(
        lambda x: re.sub(r"^(\w{2})(\w+)(@.*)$", r"\1****\3", x) if re.match(
            r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+$", str(x)) else x
    )

    # 保存结果
    df.to_excel(output_path, index=False)
    print(f"去标识化完成！文件已保存至：{output_path}")


if __name__ == "__main__":
    input_file = "/Users/kyeomun/Desktop/user_collection.xlsx"
    output_file = "/Users/kyeomun/Desktop/user_deidentified.xlsx"
    de_identify(input_file, output_file)