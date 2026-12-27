from src.my_DS_project import logger
from src.my_DS_project.config.configuration import ConfigurationManager
from src.my_DS_project.components.model_trainer import ModelTrainer

STAGE_NAME="Model Traing"

class ModelTrainingPipeline:
    def __init__(self):
        pass

    def initate_model_traing(self):
        config=ConfigurationManager()
        model_trainer_config=config.get_model_trainer_config()
        model_trainer=ModelTrainer(config=model_trainer_config)
        model_trainer.train()