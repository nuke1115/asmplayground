import subprocess
import sys
from pathlib import Path
import os

def compile_and_link(strObjDir, strBuildDir ,files, output="a.out"):
    obj_files = []

    pathObjDir = Path(strObjDir)
    pathBuildDIr = Path(strBuildDir)

    for f in files:
        f_path = Path(f)
        if not f_path.exists():
            print(f"File not found: {f}")
            continue

        # NASM으로 .o 생성

        obj_file = pathObjDir.joinpath(f_path.with_suffix(".o").name)
        
        print(f"Compiling {f} -> {obj_file}")
        result = subprocess.run(["nasm", "-f", "win64", str(f_path), "-o", str(obj_file)])
        if result.returncode != 0:
            print(f"NASM failed for {f}")
            sys.exit(1)
        obj_files.append(str(obj_file))

    if not obj_files:
        print("No object files to link.")
        sys.exit(1)

    output = pathBuildDIr.joinpath(output)

    # GCC로 링크
    print(f"Linking {obj_files} -> {output}")
    result = subprocess.run(["gcc", "-no-pie", *obj_files, "-o", str(output)])
    if result.returncode != 0:
        print("Linking failed")
        sys.exit(1)

    print(f"Build succeeded: {output}")

def mkdir(strObjPath : str, strBuildPath : str):
    if( not os.path.exists(strObjPath)):
        Path(strObjPath).mkdir()

    if (not os.path.exists(strBuildPath)):
        Path(strBuildPath).mkdir()


if __name__ == "__main__":
    # 사용자 입력 예시: python build.py "file1.asm" "file 2.asm"
    if len(sys.argv) < 1:
        print("Usage: python build.py <asm files...>")
        sys.exit(1)
    # 입력 파일 리스트
    files = sys.argv[1:]

    strObjDIr  = "objects"
    strBuildDir = "build"
    mkdir(strObjDIr,strBuildDir)

    compile_and_link(strObjDIr, strBuildDir,files, output="program")
    
