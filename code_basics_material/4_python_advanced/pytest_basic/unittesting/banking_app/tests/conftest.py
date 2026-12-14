import os
import sys

project_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

print("project path: ", project_path)

sys.path.insert(0, project_path)