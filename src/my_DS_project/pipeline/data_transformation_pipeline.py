from src.my_DS_project import logger
from src.my_DS_project.config.configuration import ConfigurationManager
from src.my_DS_project.components.data_transformation import DataTransformation

STAGE_NAME="Data Validation Stage"

class DataTransformationTrainingPipeline:
    def __init__(self):
        pass

    def initate_data_transformation(self):
        config=ConfigurationManager()
        data_transform_config=config.get_data_transformation_config()
        data_transform=DataTransformation(config=data_transform_config)
        data_transform.train_test_spliting()