
import os
import time


#测试用打印
text_key=True
def Tprint(*a,sep:str=" ",end:str="\n"):
    c=""
    for item in a:
        c+=str(item)
        c+=sep
    c.rstrip(sep)
    if text_key: print(">>",c,end=end)
"""
def tprint(a,b):
    if text_key: print(a,b)

def tprint(a,b,c):
    if text_key: print(a,b,c)
"""

#检查输入的形参类型
def fileChange_Inputcheck (a,b,c):

    if not isinstance(a,str):
        raise TypeError("文件名必须是字符串型。\nFile_Name must be a string.")
    if not isinstance(b, str):
        raise TypeError("操作方式必须是字符串型。\nOperationW_Method must be a string.")
    if not isinstance(c, str):
        raise TypeError("编码类型必须是字符串型。\nEncoding_Type must be a string.")

#添加换行符
def fileChange_Linebreak_N (File_Name:str, OperationW_Method:str= "a+", Encoding_Type:str= "utf-8"):

    fileChange_Inputcheck(File_Name, OperationW_Method, Encoding_Type)
    with open(File_Name, OperationW_Method, encoding=Encoding_Type) as file_Change:
        file_Change.seek(0, 0)
        k=file_Change.readlines()
        Tprint(k[-1], "1")
        #k2=re.search('\n', str(k[-1]))
        k2="\n" in k[-1]
        Tprint("是否有换行符", k2)
        if not k2:
            Tprint('添加换行符')
            file_Change.write("\n")

def fileChange_():
    Tprint()

#时间输出
def out_time ():
    b1, b2 = time.strftime("%Y/%m/%d %H:%M:%S").split(" ")
    b0 = b1 + " " + b2
    Tprint("1", b0)
    return b0,b1,b2

"""============================================================================================"""


# 获取脚本所在的文件夹路径
current_dir = os.path.dirname(os.path.abspath(__file__))

# 检索名称
image_extensions = ('LOG','LoG','LOg','lOG','loG','Log','lOg','log')

# 收集所有日志文件
image_files = []
for f in os.listdir(current_dir):
    if f.lower().endswith(image_extensions):
        image_files.append(f)

# 按名称排序，确保顺序稳定
image_files.sort()

print("="*40,"\n选日志择文件")

#打印使用的日志文件
Tprint("文件名", image_files)

M_1=str(image_files[0])

with open(M_1,"a+",encoding="utf-8") as log_file:

    b0, b1, b2 = out_time()

    fileChange_Linebreak_N(M_1)

    #log_file.writelines(s)
    #log_file.write("\n")
    log_file.seek(0,0)
    x1=log_file.readlines()

    log_file.seek(0, 0)
    x2=log_file.read()
    k1=b1 in x2
    Tprint('是否有当前时间',k1)
    log_file.seek(0, 0)
    k=log_file.readlines()
    Tprint(k[-1],"1","2",sep="",end="")
    if not k1:
        log_file.write(b0)
    log_file.seek(0,2)

    Tprint(log_file.readline()+"3")
    Tprint("3")
    Tprint("3")



