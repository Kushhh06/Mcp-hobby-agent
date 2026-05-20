variable "aws_region" {
  default = "ap-south-1"
}

variable "groq_api_key" {
  description = "Groq API Key"
  type        = string
  sensitive   = true
}