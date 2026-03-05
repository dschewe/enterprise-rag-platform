
provider "aws" {
  region = var.region
}

resource "aws_secretsmanager_secret" "rag" {
  name = "rag-platform-secrets"
}

resource "aws_iam_role" "ecs_task" {
  name = "rag-ecs-task"
  assume_role_policy = jsonencode({
    Version="2012-10-17",
    Statement=[{
      Effect="Allow",
      Principal={Service="ecs-tasks.amazonaws.com"},
      Action="sts:AssumeRole"
    }]
  })
}

resource "aws_iam_policy" "secrets_access" {
  name="rag-secrets-access"
  policy=jsonencode({
    Version="2012-10-17",
    Statement=[{
      Effect="Allow",
      Action=["secretsmanager:GetSecretValue"],
      Resource=aws_secretsmanager_secret.rag.arn
    }]
  })
}

resource "aws_iam_role_policy_attachment" "attach" {
  role=aws_iam_role.ecs_task.name
  policy_arn=aws_iam_policy.secrets_access.arn
}
