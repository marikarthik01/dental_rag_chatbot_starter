from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

langfuse = get_client()

with langfuse.start_as_current_observation(
    as_type="span",
    name="dovizo-connection-test",
) as span:
    span.update(output={"status": "connection_test"})

langfuse.flush()

print("Test trace submitted. Check your Langfuse dashboard.")
