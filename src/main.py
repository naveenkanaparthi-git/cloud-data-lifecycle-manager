import sys
import logging
import typer
from rich.console import Console
from pydantic import BaseModel, Field, ValidationError
import boto3
from botocore.exceptions import BotoCoreError, ClientError
from dagster import execute_pipeline, pipeline, solid
from aws_lambda_typing import context as lambda_context
from aws_lambda_typing import events

# Initialize CLI app and logging
app = typer.Typer()
console = Console()
logging.basicConfig(level=logging.INFO)


# Environment configurations
class Config(BaseModel):
    aws_region: str = Field(..., env="AWS_REGION")
    retention_policy: str = Field(..., env="RETENTION_POLICY")
    archival_policy: str = Field(..., env="ARCHIVAL_POLICY")
    s3_bucket: str = Field(..., env="S3_BUCKET")


try:
    config = Config()
except ValidationError as e:
    console.print(f"[bold red]Configuration Error:[/bold red] {e}")
    sys.exit(1)


# AWS Clients
def get_s3_client() -> boto3.client:
    try:
        return boto3.client("s3", region_name=config.aws_region)
    except (BotoCoreError, ClientError) as e:
        console.print(f"[bold red]AWS Client Error:[/bold red] {e}")
        sys.exit(1)


# Apache Iceberg setup
def setup_iceberg_table() -> None:
    # Placeholder for Iceberg table setup
    console.print("[bold green]Setting up Apache Iceberg table...[/bold green]")


# Dagster pipeline example
@solid
def apply_retention_policy(_):
    console.print("[bold blue]Applying Retention Policy...[/bold blue]")
    # Placeholder for retention policy application


@pipeline
def data_lifecycle_pipeline():
    apply_retention_policy()


# Lambda Handler
def lambda_handler(
    event: events.APIGatewayProxyEventV2, context: lambda_context.Context
) -> dict:
    console.print("[bold blue]Handling Lambda Event...[/bold blue]")
    try:
        execute_pipeline(data_lifecycle_pipeline)
        return {"statusCode": 200, "body": "Data Lifecycle Managed Successfully"}
    except Exception as e:
        logging.error(f"Error executing pipeline: {e}")
        return {"statusCode": 500, "body": "Internal Server Error"}


# CLI Commands
@app.command()
def run_pipeline() -> None:
    """
    Run the data lifecycle management pipeline.
    """
    console.print("[bold green]Running Data Lifecycle Pipeline...[/bold green]")
    try:
        execute_pipeline(data_lifecycle_pipeline)
        console.print("[bold green]Pipeline executed successfully![/bold green]")
    except Exception as e:
        console.print(f"[bold red]Error executing pipeline:[/bold red] {e}")


@app.command()
def configure() -> None:
    """
    Print the current configuration.
    """
    console.print("[bold green]Current Configuration:[/bold green]")
    console.print(config.json(indent=4))


if __name__ == "__main__":
    app()
