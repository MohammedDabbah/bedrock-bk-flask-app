from server.config.aws_config import get_bedrock_kb_client
from server.config.settings import Settings


class MovieService:
    def __init__(self) -> None:
        self.client = get_bedrock_kb_client()
        self.knowledge_base_id = Settings.BEDROCK_KB_ID
        self.model_arn = Settings.BEDROCK_MODEL_ARN

    def get_movie_answer(self, question: str) -> str:
        cleaned_question = question.strip()

        if not cleaned_question:
            return "Please enter a movie-related question."

        try:
            response = self.client.retrieve_and_generate(
                input={
                    "text": (
                        "Answer only using the knowledge base. "
                        "If the answer is not found in the knowledge base, say: "
                        "'I could not find this in the knowledge base.'\n\n"
                        f"Question: {cleaned_question}"
                    )
                },
                retrieveAndGenerateConfiguration={
                    "type": "KNOWLEDGE_BASE",
                    "knowledgeBaseConfiguration": {
                        "knowledgeBaseId": self.knowledge_base_id,
                        "modelArn": self.model_arn,
                    },
                },
            )

            return response["output"]["text"]

        except Exception as e:
            return f"Error calling Bedrock Knowledge Base: {str(e)}"


movie_service = MovieService()