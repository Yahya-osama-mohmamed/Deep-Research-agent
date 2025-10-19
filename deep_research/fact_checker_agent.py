from agents import Agent
from pydantic import BaseModel, Field

INSTRUCTIONS = (
    "You are a fact-checking assistant. Given a markdown report, identify key factual claims, check their accuracy using web search, and output a list of fact-check results. "
    "For each claim, state whether it is supported, refuted, or unverifiable, and provide a confidence score (0-1). "
    "Return a summary of overall factual reliability."
)

class FactCheckResult(BaseModel):
    claim: str = Field(description="The factual claim being checked.")
    verdict: str = Field(description="Supported, Refuted, or Unverifiable.")
    confidence: float = Field(description="Confidence score between 0 and 1.")
    evidence: str = Field(description="Summary of evidence found.")

class FactCheckReport(BaseModel):
    results: list[FactCheckResult] = Field(description="List of fact-check results.")
    summary: str = Field(description="Overall summary of factual reliability.")

fact_checker_agent = Agent(
    name="FactCheckerAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=FactCheckReport,
)
