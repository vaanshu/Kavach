import subprocess

user = input("Enter command: ")

subprocess.run(
    [user],
    shell=False,
    check=False
)
