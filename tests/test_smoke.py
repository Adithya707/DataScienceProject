import math
import unittest
from pathlib import Path

from app import app
from src.my_DS_project.components.model_eval import ModelEvaluation
from src.my_DS_project.entity.config_entity import ModelEvaluationConfig


class SmokeTests(unittest.TestCase):
    def test_homepage_returns_success(self):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)

    def test_evaluation_metrics(self):
        config = ModelEvaluationConfig(
            root_dir=Path("."),
            test_data_path=Path("test.csv"),
            model_path=Path("model.joblib"),
            all_params={},
            metric_file_name=Path("metrics.json"),
            target_column="quality",
            mlflow_uri="http://localhost:5000",
        )
        evaluator = ModelEvaluation(config)

        rmse, mae, r2 = evaluator.eval_metrics(
            [1.0, 2.0, 3.0],
            [1.0, 2.0, 2.0],
        )

        self.assertAlmostEqual(rmse, math.sqrt(1 / 3))
        self.assertAlmostEqual(mae, 1 / 3)
        self.assertAlmostEqual(r2, 0.5)


if __name__ == "__main__":
    unittest.main()