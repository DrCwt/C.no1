
import os
import time
import re

# 获取脚本所在的文件夹路径
current_dir = os.path.dirname(os.path.abspath(__file__))

# 定义要处理的图片格式（可根据需要添加）
image_extensions = ('LOG','LoG','LOg','lOG','loG','Log','lOg','log')

# 收集所有日志
image_files = []
for f in os.listdir(current_dir):
    if f.lower().endswith(image_extensions):
        image_files.append(f)

# 按名称排序，确保顺序稳定
image_files.sort()

print("文件名",image_files)

with open(str(image_files[0]),"a+",encoding="utf-8") as log_file:
    b1,b2 = time.strftime("%Y/%m/%d %H:%M:%S").split(" ")
    b0=b1+" "+b2
    print("1",b0)


    #log_file.writelines(s)
    #log_file.write("\n")
    log_file.seek(0,0)
    x1=log_file.readlines()
    log_file.seek(0, 0)
    x2=log_file.read()
    #print(x1)
    #print(x2)
    k1=b1 in x2
    print('是否有当前时间',k1)

    log_file.seek(0, 0)
    k=log_file.readlines()
    print(k[-1],"1",sep="")
    #k2=re.search('\n', str(k[-1]))
    k2="\n" in k[-1]
    print("是否有换行符",k2)
    #if k2==None:
    if not k2:
        print('添加换行符')
        log_file.write("\n")
    if not k1:
        log_file.write(b0)
    log_file.seek(0,2)
    print(log_file.readline()+"3")
    print("3")
    print("3")



