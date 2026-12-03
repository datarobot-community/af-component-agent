# This fixture provides runtime parameters for E2E testing.
# These parameters configure the LLM Gateway and model for all agent frameworks.
# Matches the configuration used in recipe-datarobot-agent-templates.
import os

import pulumi_datarobot

# Override with LLM_DEFAULT_MODEL for envs whose LLM Gateway catalog lacks the default.
default_model: str = (
    os.environ.get("LLM_DEFAULT_MODEL") or "datarobot/azure/gpt-5-mini-2025-08-07"
)

custom_model_runtime_parameters: list[
    pulumi_datarobot.CustomModelRuntimeParameterValueArgs
] = [
    # Enable DataRobot LLM Gateway for all agents (required for nat, helpful for others)
    # Uses "1" to match templates repo convention
    pulumi_datarobot.CustomModelRuntimeParameterValueArgs(
        key="LLM_USE_DATAROBOT_LLM_GATEWAY",
        type="string",
        value="1",
    ),
    # Set the default LLM model for agents using LLM Gateway
    pulumi_datarobot.CustomModelRuntimeParameterValueArgs(
        key="LLM_DEFAULT_MODEL",
        type="string",
        value=default_model,
    ),
]
