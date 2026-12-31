from anthropic import AnthropicFoundry

from app.config import settings


def create_client() -> AnthropicFoundry:

    if not settings.foundry_base_url:
        raise ValueError("Foundry base URL is missing.")

    if not settings.foundry_api_key.get_secret_value():
        raise ValueError("Foundry API key is missing.")

    return AnthropicFoundry(
        base_url=settings.foundry_base_url,
        api_key=settings.foundry_api_key.get_secret_value(),
        timeout=60.0,
        max_retries=0,
    )


def send_message(prompt: str):

    with create_client() as client:
        response = client.messages.create(
            model=settings.claude_deployment_name,
            max_tokens=512,
            system="You are a helpful senior software engineer.",
            messages=[{"role": "user", "content": prompt}],
        )

    return response


if __name__ == "__main__":
    response = send_message("Explain dependency injection in C# in three sentences.")

    print("\nClaude Response:\n")

    for block in response.content:
        if block.type == "text":
            print(block.text)

    print("\nModel:", response.model)
    print("Input tokens:", response.usage.input_tokens)
    print("Output tokens:", response.usage.output_tokens)
    print("Stop reason:", response.stop_reason)
