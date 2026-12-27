import os
import yaml
from src.my_DS_project import logger
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Any
from box.exceptions import BoxValueError, BoxKeyError

"""
example = {"key1": "value1", "key2": "value2"}
from box import ConfigBox
example_box = ConfigBox(example)
example_box.key1

def get_product(x:int,y:int)->int:
  return x*y

get_product(2,"4") #This will return 44

to make it strict and return error we use ensue annotation
from ensure import ensure_annotations
@ensure_annotations
def get_product(x:int,y:int)->int:
  return x*y

get_product(2,"4") #Now this will return error because y is not int

"""

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """Reads a yaml file and returns it as a ConfigBox object.

    Args:
        path_to_yaml (Path): Path to the yaml file.

    Returns:
        ConfigBox: ConfigBox object containing the yaml file contents.
    """
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
    except BoxValueError as e:
        logger.error(f"Error occurred while loading YAML file: {e}")
        raise
    except BoxKeyError as e:
        logger.error(f"Error occurred while accessing YAML file: {e}")
        raise
    logger.info(f"Yaml file loaded successfully from: {path_to_yaml}")
    return ConfigBox(content)

@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):
    """Creates directories if they don't exist.

    Args:
        path_to_directories (list): List of directory paths to create.
        verbose (bool, optional): If True, logs the creation of directories. Defaults to True.
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logger.info(f"Directory created at: {path}")

@ensure_annotations
def save_json(path: Path, data: dict):
    """Saves a dictionary as a JSON file.

    Args:
        path (Path): Path to save the JSON file.
        data (dict): Dictionary to save as JSON.
    """
    with open(path, "w") as json_file:
        json.dump(data, json_file, indent=4)
    logger.info(f"JSON file saved at: {path}")

@ensure_annotations
def load_json(path: Path) -> ConfigBox:
    """Loads a JSON file and returns it as a ConfigBox object.

    Args:
        path (Path): Path to the JSON file.

    Returns:
        ConfigBox: ConfigBox object containing the JSON file contents.
    """
    with open(path, "r") as json_file:
        content = json.load(json_file)
    logger.info(f"JSON file loaded successfully from: {path}")
    return ConfigBox(content)

@ensure_annotations
def save_bin(data: Any, path: Path):
    """Saves data as a binary file using joblib.

    Args:
        data (Any): Data to save.
        path (Path): Path to save the binary file.
    """
    joblib.dump(data, path)
    logger.info(f"Binary file saved at: {path}")

@ensure_annotations
def load_bin(path: Path) -> Any:
    """Loads a binary file using joblib.

    Args:
        path (Path): Path to the binary file.

    Returns:
        Any: Data loaded from the binary file.
    """
    data = joblib.load(path)
    logger.info(f"Binary file loaded successfully from: {path}")
    return data