import boto3
from server.config.settings import Settings


def get_bedrock_kb_client():
    return boto3.client(
        service_name="bedrock-agent-runtime",
        region_name=Settings.AWS_REGION,
    )