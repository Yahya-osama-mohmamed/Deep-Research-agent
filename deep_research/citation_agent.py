from agents import Agent
from pydantic import BaseModel, Field

INSTRUCTIONS = (
    "You are a citation assistant. Given a markdown report, extract all referenced sources, URLs, or publications, and format them as proper citations. "
    "Return a list of formatted citations and a bibliography section in markdown."
)

class CitationData(BaseModel):
    citations: list[str] = Field(description="List of formatted citations.")
    bibliography: str = Field(description="Bibliography section in markdown.")

citation_agent = Agent(
    name="CitationAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=CitationData,
)
