from worktree_guard.cli import inspect
import subprocess

def test_inspect_repo(tmp_path):
    subprocess.run(["git","-C",str(tmp_path),"init"], check=True, capture_output=True)
    subprocess.run(["git","-C",str(tmp_path),"config","user.email","test@example.com"], check=True)
    subprocess.run(["git","-C",str(tmp_path),"config","user.name","Test"], check=True)
    (tmp_path/"a").write_text("x")
    subprocess.run(["git","-C",str(tmp_path),"add","."], check=True)
    subprocess.run(["git","-C",str(tmp_path),"commit","-m","init"], check=True, capture_output=True)
    result = inspect(tmp_path)
    assert result["head"]
