from src.my_DS_project import logger
from src.my_DS_project.config.configuration import ConfigurationManager
from src.my_DS_project.components.model_eval import ModelEvaluation

STAGE_NAME="Model Traing"

class ModelTrainingPipeline:
    def __init__(self):
        pass

    def initate_model_eval(self):
        config=ConfigurationManager()
        model_eval_config=config.get_model_evaluation_config()
        model_eval=ModelEvaluation(config=model_eval_config)
        model_eval.log_into_mlflow()