import ssl
ssl._create_default_https_context = ssl._create_unverified_context

from agno.agent.agent import Agent
from agno.team import Team
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI

from agno.models.deepseek import DeepSeek
from agno.models.openai.responses import OpenAIResponses

from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv

from src.tools.tools_renata import consultar_produtos_yaml, consultar_cnpj, get_all, human_notification, contato_invalido, is_email
from src.prompts.get_prompt import get_remote_prompt

load_dotenv()

from openinference.instrumentation.agno import AgnoInstrumentor
from opentelemetry import trace as trace_api
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
import base64
import os

# Set environment variables for Langfuse
LANGFUSE_AUTH = base64.b64encode(
    f"{os.getenv('LANGFUSE_PUBLIC_KEY')}:{os.getenv('LANGFUSE_SECRET_KEY')}".encode()
).decode()
os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"] = "https://langfuse-web-production-0f82.up.railway.app/api/public/otel"
os.environ["OTEL_EXPORTER_OTLP_HEADERS"] = f"Authorization=Basic {LANGFUSE_AUTH}"

# Configure the tracer provider
tracer_provider = TracerProvider()
tracer_provider.add_span_processor(SimpleSpanProcessor(OTLPSpanExporter()))
trace_api.set_tracer_provider(tracer_provider=tracer_provider)

# Start instrumenting agno
AgnoInstrumentor().instrument()

db = SqliteDb(db_file="tmp/data_renata.db")

renata_agent = Agent(
    id="renata_v3",
    name='Renata_SDR',
    instructions=get_remote_prompt,
    model=OpenAIResponses("gpt-5.2"),
    db=db,
    tools=[consultar_produtos_yaml, consultar_cnpj, get_all, human_notification, contato_invalido, is_email],
    enable_session_summaries=True,
    add_session_summary_to_context=True,
    add_history_to_context=True, 
    num_history_runs=1, 
    store_tool_messages=False,
    markdown=True,
)


agent_os = AgentOS(agents=[renata_agent])
app = agent_os.get_app()

import asyncio

if __name__ == "__main__":
    agent_os.serve(app="renata_os:app", reload=True)