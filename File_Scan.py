import shutil
from pathlib import Path

file_types = {
        ".pdf": "PDF",
        ".doc": "Word",
        ".docx": "Word",
        ".jpg": "Image",
        ".png": "Image",
        ".jpeg": "Image",
        ".mp4": "Video",
        ".mp3": "Music",
    }

file_path = Path('E:/学习资料')

## file scan
def scan_folder(folder):
    files = []
    for item in folder.iterdir():
        per_file = {}
        if item.is_file():
            per_file['name'] = item.name
            per_file['suffix'] = item.suffix
            per_file['is_file'] = True
            per_file['size'] = item.stat().st_size
            per_file['path'] = item
        else:
            per_file['name'] = item.name
            per_file['suffix'] = '目录'
            per_file['is_file'] = False
            per_file['size'] = '--'
            per_file['path'] = item
        files.append(per_file)
    return files

## print
def print_file(file):
    for f in file:
        print("=" * 50)
        print(f"文件名：{f['name']}")
        print(f"类型：{f['suffix']}")
        print(f"是否文件：{f['is_file']}")
        print(f"文件大小：{f['size']}")
        print(f"完整路径：{f['path']}")

## file classification
# def file_classify(floder):
#     for item in floder.iterdir():
#         if item.is_file():
#             target_dir = floder / item.suffix[1:].lower()
#             target_dir.mkdir(exist_ok=True)
#             shutil.move(str(item), str(target_dir))

def file_classify(files,folder):
    for item in files:
        if item['is_file']:

            target_dir = folder / file_types.get(item['suffix'], 'Other')
            target_dir.mkdir(exist_ok=True)
            shutil.move(item['path'], str(target_dir))
            print(f"\"{item['name']}\" 移动成功！")
        else:
            print(f"\"{item['name']}\"不是文件，移动失败！")




files = scan_folder(file_path)
print_file(files)
file_classify(files, file_path)





