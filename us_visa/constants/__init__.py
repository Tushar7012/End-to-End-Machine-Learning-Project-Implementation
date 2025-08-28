import os
from datetime import datetime

# ==================================================
# --- Main Project Constants ---
# ==================================================
ROOT_DIR = os.getcwd()  # Gets the current working directory
CONFIG_DIR = "config"
CONFIG_FILE_NAME = "config.yaml"
CONFIG_FILE_PATH = os.path.join(ROOT_DIR, CONFIG_DIR, CONFIG_FILE_NAME)

CURRENT_TIME_STAMP = f"{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}"

# ==================================================
# --- Training Pipeline Constants ---
# ==================================================
PIPELINE_NAME = "housing"
PIPELINE_ARTIFACT_DIR = os.path.join(ROOT_DIR, PIPELINE_NAME, "artifact")

# ==================================================
# --- Data Ingestion Constants ---
# ==================================================
# Key names from config.yaml
DATA_INGESTION_CONFIG_KEY = "data_ingestion_config"
DATA_INGESTION_ARTIFACT_DIR_KEY = "data_ingestion_artifact_dir"
DATA_INGESTION_DOWNLOAD_URL_KEY = "dataset_download_url"
DATA_INGESTION_RAW_DATA_DIR_KEY = "raw_data_dir"
DATA_INGESTION_TGZ_DOWNLOAD_DIR_KEY = "tgz_download_dir"
DATA_INGESTION_INGESTED_DIR_NAME_KEY = "ingested_dir"
DATA_INGESTION_TRAIN_DIR_KEY = "ingested_train_dir"
DATA_INGESTION_TEST_DIR_KEY = "ingested_test_dir"

# Fixed directory and file names
RAW_DATA_DIR_NAME = "raw_data"
TGZ_DOWNLOAD_DIR_NAME = "tgz_data"
INGESTED_DIR_NAME = "ingested"
TRAIN_FILE_NAME = "train.csv"
TEST_FILE_NAME = "test.csv"

# ==================================================
# --- Data Validation Constants ---
# ==================================================
# Key names from config.yaml
DATA_VALIDATION_CONFIG_KEY = "data_validation_config"
DATA_VALIDATION_SCHEMA_NAME_KEY = "schema_file_name"
DATA_VALIDATION_ARTIFACT_DIR_KEY = "data_validation_artifact_dir"
DATA_VALIDATION_REPORT_FILE_PATH_KEY = "report_file_path"
DATA_VALIDATION_REPORT_PAGE_FILE_PATH_KEY = "report_page_file_path"

# Fixed file name
SCHEMA_FILE_NAME = "schema.yaml"

# ==================================================
# --- Data Transformation Constants ---
# ==================================================
# Key names from config.yaml
DATA_TRANSFORMATION_CONFIG_KEY = "data_transformation_config"
DATA_TRANSFORMATION_ARTIFACT_DIR_KEY = "data_transformation_artifact_dir"
DATA_TRANSFORMATION_ADD_BEDROOM_PER_ROOM_KEY = "add_bedroom_per_room"
DATA_TRANSFORMATION_DIR_NAME_KEY = "transformed_dir"
DATA_TRANSFORMATION_TRAIN_DIR_KEY = "transformed_train_dir"
DATA_TRANSFORMATION_TEST_DIR_KEY = "transformed_test_dir"
DATA_TRANSFORMATION_PREPROCESSING_OBJ_FILE_KEY = "preprocessed_object_file_name"

# Fixed directory and file names
TRANSFORMED_DIR_NAME = "transformed"
PREPROCESSING_OBJECT_FILE_NAME = "preprocessor.pkl"

# ==================================================
# --- Model Trainer Constants ---
# ==================================================
# Key names from config.yaml
MODEL_TRAINER_CONFIG_KEY = "model_trainer_config"
MODEL_TRAINER_ARTIFACT_DIR_KEY = "model_trainer_artifact_dir"
MODEL_TRAINER_TRAINED_MODEL_DIR_KEY = "trained_model_dir"
MODEL_TRAINER_MODEL_FILE_NAME_KEY = "model_file_name"
MODEL_TRAINER_BASE_ACCURACY_KEY = "base_accuracy"
MODEL_TRAINER_MODEL_CONFIG_DIR_KEY = "model_config_dir"
MODEL_TRAINER_MODEL_CONFIG_FILE_NAME_KEY = "model_config_file_name"

# Fixed directory and file names
TRAINED_MODEL_DIR_NAME = "trained_model"
MODEL_FILE_NAME = "model.pkl"

# ==================================================
# --- Model Evaluation Constants ---
# ==================================================
# Key names from config.yaml
MODEL_EVALUATION_CONFIG_KEY = "model_evaluation_config"
MODEL_EVALUATION_ARTIFACT_DIR_KEY = "model_evaluation_artifact_dir"
MODEL_EVALUATION_FILE_NAME_KEY = "model_evaluation_file_name"

# ==================================================
# --- Model Pusher Constants ---
# ==================================================
# Key names from config.yaml
MODEL_PUSHER_CONFIG_KEY = "model_pusher_config"
MODEL_PUSHER_ARTIFACT_DIR_KEY = "model_pusher_artifact_dir"
MODEL_PUSHER_EXPORT_DIR_KEY = "model_export_dir"

# Fixed directory name
MODEL_EXPORT_DIR_NAME = "saved_models"