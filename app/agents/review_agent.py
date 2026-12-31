import asyncio
from tempfile import TemporaryDirectory

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    query,
)

from app.config import settings


async def run_agent(prompt: str):

    if not settings.foundry_base_url:
        raise ValueError("Foundry base URL is missing.")

    if not settings.foundry_api_key.get_secret_value():
        raise ValueError("Foundry API key is missing.")

    with TemporaryDirectory() as working_directory:
        options = ClaudeAgentOptions(
            system_prompt=("You are a helpful senior software engineer."),
            model=settings.claude_deployment_name,
            env={
                "CLAUDE_CODE_USE_FOUNDRY": "1",
                "ANTHROPIC_FOUNDRY_BASE_URL": (settings.foundry_base_url),
                "ANTHROPIC_FOUNDRY_API_KEY": (
                    settings.foundry_api_key.get_secret_value()
                ),
                "ANTHROPIC_DEFAULT_SONNET_MODEL": (settings.claude_deployment_name),
            },
            cwd=working_directory,
            tools=[],
            mcp_servers={},
            strict_mcp_config=True,
            setting_sources=[],
            permission_mode="dontAsk",
            max_turns=1,
        )

        async for message in query(prompt=prompt, options=options):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        print(block.text)

            elif isinstance(message, ResultMessage):
                print("\nStatus:", message.subtype)
                print("Error:", message.is_error)
                print("Turns:", message.num_turns)
                print("Duration (ms):", message.duration_ms)
                print("Usage:", message.usage)
                print("SDK cost estimate:", message.total_cost_usd)


if __name__ == "__main__":
    asyncio.run(run_agent("Explain dependency injection in C# in three sentences."))
