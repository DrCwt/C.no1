
import os
from time import sleep

version = "0.1.3a"

def rename_images():

    n_1 = "模式选择"
    select_mode = int(input(f"{n_1:=^40}\n(1.自定义文件名;2.自动对齐右R)\n选择 :"))
    print("重命名中....\n"+"="*40)
    if select_mode == 1:
        # 将获取的输入转为字符串格式
        frist_name: str = str(input("自定义文件名为(X+001)\nX = "))

    # 获取脚本所在的文件夹路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 定义要处理的图片格式（可根据需要添加）
    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff','.heic')
    
    # 收集所有图片文件
    image_files = []
    for f in os.listdir(current_dir):
        if f.lower().endswith(image_extensions):
            image_files.append(f)

    
    # 按名称排序，确保顺序稳定
    image_files.sort()
    
    # 开始重命名
    count = 1
    for filename in image_files:
        # 获取文件扩展名
        file_ext = os.path.splitext(filename)[1]

        # 构建新文件名
        if select_mode == 1:#1.自定义文件名
            new_name = f"{frist_name}{count:0>4}{file_ext}"

        #elif select_mode == 2:#2.自动对齐左L
        #    new_name = f"{count:0<4}{file_ext}"

        elif select_mode == 2:#3.自动对齐右R
            new_name = f"{count:0>4}{file_ext}"

        else :#其他输入
            new_name = f"{count}{file_ext}"

        # 构建完整路径
        old_path = os.path.join(current_dir, filename)
        new_path = os.path.join(current_dir, new_name)
        
        # 执行重命名
        os.rename(old_path, new_path)
        print(f"已将  {filename: <15} 重命名为  {new_name}")
        count += 1
    #神秘等待
    sleep(2)
    print("="*40+"\n✅ 所有图片重命名完成！")


if __name__ == "__main__":
    rename_images()
    #sleep(20)
    input("按下任意按键结束")
