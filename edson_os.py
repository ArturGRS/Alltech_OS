import ssl
ssl._create_default_https_context = ssl._create_unverified_context

from agno.agent.agent import Agent
from agno.team import Team
from agno.os import AgentOS
from agno.os.interfaces.agui import AGUI

from agno.models.deepseek import DeepSeek
from agno.models.openai.responses import OpenAIResponses

from agno.db.sqlite import SqliteDb
db = SqliteDb(db_file="tmp/data_edson.db")

from typing import Dict, Any, List, Optional, Union
from dotenv import load_dotenv
load_dotenv()

#from tools.tool_products import consultar_produtos_yaml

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

from agno.agent import RunEvent

def obter_instrucoes_dinamicas(agent: Agent, session_state: Dict[str, Any] = None) -> str:
    # Use session_state directly if available, as agent.session_state might be outdated
    state = session_state if session_state is not None else (agent.session_state or {})
    maquinario = state.get("maquinario", "maquinário não especificado")
    
    return f"""
    Você é o Edson, uma assistente técnica especializada em máquinas agrícolas.
    Você está atendendo um cliente que possui a seguinte máquina: {maquinario}.
    Responda de forma profissional e técnica, focando nas especificidades desta máquina.
    Se não souber o maquinário, peça para o cliente especificar.
    """

edson_agent = Agent(
    id="edson_v2",
    name='Edson Especialista',
    instructions=obter_instrucoes_dinamicas,
    model=OpenAIResponses("gpt-5.2"),
    db=db,
    #tools=[consultar_produtos_yaml],
    enable_session_summaries=True,
    add_history_to_context=True, 
    add_session_summary_to_context=True,
    num_history_runs=3, 
    markdown=True,
)

agent_os = AgentOS(agents=[edson_agent])

app = agent_os.get_app()

import asyncio

if __name__ == "__main__":
    agent_os.serve(app="edson_os:app", reload=True)