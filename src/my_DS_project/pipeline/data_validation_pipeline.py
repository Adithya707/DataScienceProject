from src.my_DS_project import logger
from src.my_DS_project.config.configuration import ConfigurationManager
from src.my_DS_project.components.data_validation import DataValidation

STAGE_NAME="Data Validation Stage"

class DataValidationTrainingPipeline:
    def __init__(self):
        pass

    def initate_data_validation(self):
        config=ConfigurationManager()
        data_validation_config=config.get_data_validation_config()
        data_validation=DataValidation(config=data_validation_config)
        data_validation.validate_all_columns()