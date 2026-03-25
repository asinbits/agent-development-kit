import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from weather_agent.agent import weather_agent
from weather_agent.utils import call_agent_async

APP_NAME = "agentic_weather_app"
USER_ID = "user_1"
SESSION_ID = "session_001"  # Static ID for simplicity

# Manage chat history and state for different users and sessions
session_service = InMemorySessionService()

# The engine to orchestrate the interaction flow.
runner = Runner(
    agent=weather_agent,
    app_name=APP_NAME,
    session_service=session_service,
)


async def init_session(app_name: str, user_id: str, session_id: str, state: dict):
    await session_service.create_session(
        app_name=app_name, user_id=user_id, session_id=session_id, state=state
    )
    print(
        f"Session created: App='{app_name}', User='{user_id}', Session='{session_id}'"
    )
    return


async def main():
    initial_state = {"user_preference_temp_unit": "Celsius"}
    await init_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID, state=initial_state
    )
    await call_agent_async(
        "Hello there",
        runner=runner,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )
    await call_agent_async(
        "What's the weather like in London?",
        runner=runner,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )
    await call_agent_async(
        "Alright! Thanks.",
        runner=runner,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"An error occurred: {e}")
