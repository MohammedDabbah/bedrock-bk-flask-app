Project Title:

MovieMind – Christopher Nolan Movie Knowledge Explorer (RAG Application)

⸻

Topic Chosen:

This project focuses on providing information about Christopher Nolan movies using a Retrieval-Augmented Generation (RAG) approach. The application allows users to ask questions about Nolan’s films and receive AI-generated answers based on a custom knowledge base.

⸻

Documents Used:

The knowledge base was created using the following TXT documents:
	1.	inception.txt
	2.	interstellar.txt
	3.	oppenheimer.txt
	4.	tenet.txt
	5.	dunkirk.txt
	6.	memento.txt

⸻

How the Application Works:

The application is a Flask-based web app that allows users to submit questions through a simple, movie-themed interface. When a question is submitted, the app uses the AWS boto3 SDK to query an Amazon Bedrock Knowledge Base.

The knowledge base retrieves relevant information from the indexed movie documents, and a foundation model generates a natural language response. The response is then displayed to the user on the web page.

The system follows this pipeline:
User Question → Flask App → Bedrock Knowledge Base → Retrieved Documents → Model Response → Display Answer

⸻

Public URL During Testing:

http://54.90.83.228:5000/

⸻

AWS Resources Deleted After Completion:

After completing the testing phase, all AWS resources created for this project were deleted to prevent unnecessary charges. These resources include:
	•	Amazon EC2 instance, key pairs, and security groups
	•	Associated EBS volumes
	•	Amazon Bedrock Knowledge Base
	•	Amazon OpenSearch Serverless collection
	•	Amazon S3 bucket used for document storage
	•	IAM access keys and roles

⸻

Technologies Used:
	•	Python + Flask
	•	AWS Bedrock (Knowledge Base + Foundation Model)
	•	boto3 SDK
	•	Docker (containerization)
	•	Amazon EC2 (deployment)
