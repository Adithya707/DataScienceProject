from src.my_DS_project import logger
from src.my_DS_project.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline
from src.my_DS_project.pipeline.data_validation_pipeline import DataValidationTrainingPipeline
from src.my_DS_project.pipeline.data_transformation_pipeline import DataTransformationTrainingPipeline
from src.my_DS_project.pipeline.model_trainer_pipeline import ModelTrainingPipeline
from src.my_DS_project.pipeline.model_evaluvation_pipeline import ModelEvalPipeline

STAGE_NAME="Data Ingestion Stage"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
    obj=DataIngestionTrainingPipeline()
    obj.initate_data_ingestion()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Data Validation Stage"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
    obj=DataValidationTrainingPipeline()
    obj.initate_data_validation()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Data Transformation"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
    obj=DataTransformationTrainingPipeline()
    obj.initate_data_transformation()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model Training Pipeline"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
    obj=ModelTrainingPipeline()
    obj.initate_model_traing()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model Evaluvation Pipeline"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
    obj=ModelEvalPipeline()
    obj.initate_model_eval()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e