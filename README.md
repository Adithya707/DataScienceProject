# DataScienceProject

### Workflows--ML Pipeline

1. Data Ingestion
2. Data Validation (To validate input schema)
3. Data Transformation
4. Model Trainer
5. Model Evaluvation

## Workflows
1. Update config.yaml
2. Update schema.yaml
3. Update params.yaml
4. Update the entity
5. Update the configuration manager in src config
6. Update the components
7. Update the pipeline
8. Update the main.py

## ML flow server
 mlflow server   --backend-store-uri sqlite:///mlflow.db   --host 127.0.0.1   --port 5000

## Test cases added
python -m pytest tests -v

## Dockerised image
docker pull adithya00seven/data-science-project:latest
docker run -d --name ds-container -p 127.0.0.1:8080:8080 -p 127.0.0.1:5000:5000 adithya00seven/data-science-project:latest