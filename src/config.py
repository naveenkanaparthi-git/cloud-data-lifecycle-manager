from pydantic import BaseSettings, Field
from typing import List


class Settings(BaseSettings):
    # AWS Configuration
    aws_access_key_id: str = Field(..., env="AWS_ACCESS_KEY_ID")
    aws_secret_access_key: str = Field(..., env="AWS_SECRET_ACCESS_KEY")
    aws_region_name: str = Field(default="us-west-2", env="AWS_REGION_NAME")

    # AWS Glue Configuration
    glue_database_name: str = Field(..., env="GLUE_DATABASE_NAME")
    glue_table_name: str = Field(..., env="GLUE_TABLE_NAME")

    # Apache Iceberg Configuration
    iceberg_catalog_name: str = Field(..., env="ICEBERG_CATALOG_NAME")
    iceberg_warehouse_path: str = Field(..., env="ICEBERG_WAREHOUSE_PATH")

    # Dagster Configuration
    dagster_instance_name: str = Field(
        default="data_lifecycle_manager", env="DAGSTER_INSTANCE_NAME"
    )

    # Monitoring and Alerting
    monitoring_enabled: bool = Field(default=True, env="MONITORING_ENABLED")
    alerting_emails: List[str] = Field(default=[], env="ALERTING_EMAILS")

    # Data Lifecycle Management
    retention_period_days: int = Field(default=365, env="RETENTION_PERIOD_DAYS")
    archival_policy: str = Field(default="S3", env="ARCHIVAL_POLICY")
    custom_rules: List[str] = Field(default=[], env="CUSTOM_RULES")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
