import os

# -----------------------------------------
# Utility Functions
# -----------------------------------------

def create_directory(path: str):
    os.makedirs(path, exist_ok=True)
    print(f"[DIR] Created: {path}")


def create_file(path: str, content: str = ""):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[FILE] Created: {path}")


# -----------------------------------------
# Project Structure Definition
# -----------------------------------------

def build_structure(base_path="."):
    """
    Builds the required project structure directly inside the current folder.
    """

    # ---------------------------
    # Top-level files
    # ---------------------------
    top_files = {
        "README.md": "# Softlight Agent Framework\n",
        "pyproject.toml": "[tool.poetry]\nname = \"softlight\"\nversion = \"0.1.0\"",
        "requirements.txt": "",
        ".gitignore": "*.pyc\n__pycache__/\nlogs/\n",
        "main.py": "def main():\n    print('Softlight Agent Starting...')\n\nif __name__ == '__main__':\n    main()\n",
    }

    # ---------------------------
    # Directory layout
    # ---------------------------
    directories = [
        "config",
        "config/selectors",

        "core",
        "core/task_interpreter",
        "core/browser",
        "core/detection",
        "core/executor",
        "core/capture",
        "core/error_handling",
        "core/output",

        "datasets",
        "datasets/notion/create_database",
        "datasets/linear",

        "logs",

        "tests",

        "utils",
    ]

    # ---------------------------
    # Files with content
    # ---------------------------
    file_structure = {
        "config/settings.py": "",
        "config/app_registry.json": "{\n  \"apps\": []\n}\n",

        "core/task_interpreter/__init__.py": "",
        "core/task_interpreter/intent_extractor.py": "",
        "core/task_interpreter/task_planner.py": "",
        "core/task_interpreter/task_schema.py": "",

        "core/browser/__init__.py": "",
        "core/browser/browser_manager.py": "",
        "core/browser/session_manager.py": "",
        "core/browser/auth_detector.py": "",

        "core/detection/__init__.py": "",
        "core/detection/dom_detector.py": "",
        "core/detection/vision_detector.py": "",
        "core/detection/fusion_engine.py": "",
        "core/detection/bounding_box_utils.py": "",

        "core/executor/__init__.py": "",
        "core/executor/action_executor.py": "",
        "core/executor/state_validator.py": "",
        "core/executor/retry_engine.py": "",

        "core/capture/__init__.py": "",
        "core/capture/screenshot_manager.py": "",
        "core/capture/annotator.py": "",
        "core/capture/dom_snapshot.py": "",
        "core/capture/storage_manager.py": "",

        "core/error_handling/__init__.py": "",
        "core/error_handling/exceptions.py": "",
        "core/error_handling/recovery_manager.py": "",

        "core/output/__init__.py": "",
        "core/output/walkthrough_generator.py": "",
        "core/output/dataset_exporter.py": "",
        "core/output/summarizer.py": "",

        "logs/agent.log": "",
        "logs/error.log": "",

        "tests/test_task_interpreter.py": "",
        "tests/test_browser_manager.py": "",
        "tests/test_detection_engine.py": "",
        "tests/test_action_executor.py": "",
        "tests/test_state_capture.py": "",
        "tests/test_error_handling.py": "",

        "utils/helpers.py": "",
        "utils/timer.py": "",
        "utils/validators.py": "",
    }

    print("\n=== Creating Project Structure in Current Folder ===\n")

    # Create directories
    for d in directories:
        create_directory(os.path.join(base_path, d))

    # Create top-level files
    for filename, content in top_files.items():
        create_file(os.path.join(base_path, filename), content)

    # Create nested files
    for filepath, content in file_structure.items():
        create_file(os.path.join(base_path, filepath), content)

    print("\n=== Project Structure Created Successfully ===\n")


# -----------------------------------------
# Script Execution
# -----------------------------------------
if __name__ == "__main__":
    build_structure()
