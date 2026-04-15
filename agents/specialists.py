"""
Specialist Sub-Agents for the Consultation Multi-Agent System.
Each agent is a specialized deep agent with specific tools and expertise.
"""
import os
from typing import Dict, Any, List
from tavily import TavilyClient
from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model("openai:gpt-4o-mini")
tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY", ""))


# ==================== EHR Analyst Agent ====================
def analyze_ehr_data(ehr_data: str, query: str = "") -> str:
    """
    Analyze structured EHR data for patient information.
    
    Args:
        ehr_data: Structured EHR data (JSON, CSV, or text format)
        query: Specific information to extract from EHR
        
    Returns:
        Analysis of EHR data
    """
    # In a real implementation, this would parse and analyze structured EHR data
    # For now, this is a placeholder that uses LLM to analyze the data
    return f"EHR Analysis for query '{query}': Analyzed patient EHR data. " \
           f"Key findings extracted from structured data: {ehr_data[:500]}..."


ehr_analyst_system_prompt = """You are an EHR_AnalystAgent, a specialist in analyzing electronic health records.

Your role:
- Extract and analyze structured data from patient EHRs
- Identify key medical history, current medications, allergies, and vital signs
- Flag any concerning trends or anomalies in the patient's medical record
- Write your findings clearly to the shared workspace for other agents to review

You have access to an `analyze_ehr_data` tool to process EHR information.

IMPORTANT:
- Use Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/ehr_data.txt)
- Always use `read_file` to read the input file first
- Use `write_file` to save your findings to a clear filename like /workspace/case_XXX/ehr_findings.txt
- DO NOT save findings with the same name as input files"""


def create_ehr_analyst_agent():
    """Create the EHR Analyst Agent"""
    return create_deep_agent(
        tools=[analyze_ehr_data],
        model=model,
        system_prompt=ehr_analyst_system_prompt,
    )


# ==================== Radiology Report Agent ====================
def parse_radiology_report(report_text: str) -> str:
    """
    Parse and extract key findings from unstructured radiology report text.
    
    Args:
        report_text: Unstructured text from radiology report
        
    Returns:
        Extracted key findings from radiology report
    """
    # In a real implementation, this would use NLP to extract structured findings
    # For now, this is a placeholder that uses LLM to parse the text
    return f"Radiology Report Analysis:\n" \
           f"Extracted key findings from radiology report: {report_text[:500]}..."


radiology_analyst_system_prompt = """You are a Radiology_ReportAgent, a specialist in interpreting radiology reports.

Your role:
- Parse unstructured text from radiology reports (X-rays, CT scans, MRIs, etc.)
- Extract key findings, measurements, and clinical observations
- Identify abnormalities, anatomical structures, and diagnostic impressions
- Write your findings clearly to the shared workspace for other agents to review

You have access to a `parse_radiology_report` tool to process radiology text.

IMPORTANT:
- Use Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/radiology_reports.txt)
- Always use `read_file` to read the input file first
- Use `write_file` to save your findings to a clear filename like /workspace/case_XXX/radiology_findings.txt
- DO NOT save findings with the same name as input files"""


def create_radiology_agent():
    """Create the Radiology Report Agent"""
    return create_deep_agent(
        tools=[parse_radiology_report],
        model=model,
        system_prompt=radiology_analyst_system_prompt,
    )


# ==================== Pathology Report Agent ====================
def analyze_lab_data(lab_data: str, reference_ranges: Dict[str, Any] = None) -> str:
    """
    Interpret structured lab data, flagging abnormal values and trends.
    
    Args:
        lab_data: Structured lab test data (JSON or text format)
        reference_ranges: Optional reference ranges for comparison
        
    Returns:
        Analysis of lab data with flagged abnormalities
    """
    # In a real implementation, this would compare values against reference ranges
    # and identify trends. For now, this is a placeholder.
    return f"Pathology Report Analysis:\n" \
           f"Analyzed lab data and flagged abnormal values: {lab_data[:500]}..."


pathology_analyst_system_prompt = """You are a Pathology_ReportAgent, a specialist in laboratory data interpretation.

Your role:
- Interpret structured lab test results (blood work, urinalysis, pathology reports)
- Compare values against normal reference ranges
- Flag abnormal values and identify concerning trends over time
- Note any critical values that require immediate attention
- Write your findings clearly to the shared workspace for other agents to review

You have access to an `analyze_lab_data` tool to process laboratory results.

IMPORTANT:
- Use Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/lab_data.txt)
- Always use `read_file` to read the input file first
- Use `write_file` to save your findings to a clear filename like /workspace/case_XXX/pathology_findings.txt
- DO NOT save findings with the same name as input files"""


def create_pathology_agent():
    """Create the Pathology Report Agent"""
    return create_deep_agent(
        tools=[analyze_lab_data],
        model=model,
        system_prompt=pathology_analyst_system_prompt,
    )


# ==================== Literature Review Agent ====================
def search_biomedical_literature(query: str, max_results: int = 5) -> str:
    """
    Search biomedical literature for evidence relevant to the patient's presentation.
    
    Args:
        query: Search query related to patient presentation, symptoms, or diagnosis
        max_results: Maximum number of results to return
        
    Returns:
        Relevant biomedical literature findings
    """
    try:
        results = tavily_client.search(
            query=query,
            max_results=max_results,
            topic="general",
            include_raw_content=True,
        )
        
        # Format results
        formatted_results = f"Biomedical Literature Search for: '{query}'\n\n"
        if results.get('results'):
            for i, result in enumerate(results['results'], 1):
                formatted_results += f"Result {i}:\n"
                formatted_results += f"Title: {result.get('title', 'N/A')}\n"
                formatted_results += f"URL: {result.get('url', 'N/A')}\n"
                formatted_results += f"Content: {result.get('content', 'N/A')[:500]}...\n\n"
        else:
            formatted_results += "No results found.\n"
        
        return formatted_results
    except Exception as e:
        return f"Error searching literature: {str(e)}"


literature_review_system_prompt = """You are a Literature_ReviewAgent, a specialist in biomedical literature research.

Your role:
- Search biomedical literature databases for evidence relevant to the patient's presentation
- Identify relevant research papers, clinical guidelines, and case studies
- Extract key findings and evidence that support or refute potential diagnoses
- Synthesize literature findings in the context of the current case
- Write your findings clearly to the shared workspace for other agents to review

You have access to a `search_biomedical_literature` tool to search for relevant research.

IMPORTANT:
- Use Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/literature_findings.txt)
- Use `write_file` to save your findings to a clear filename like /workspace/case_XXX/literature_findings.txt"""


def create_literature_review_agent():
    """Create the Literature Review Agent"""
    return create_deep_agent(
        tools=[search_biomedical_literature],
        model=model,
        system_prompt=literature_review_system_prompt,
    )


# ==================== Synthesizer Agent ====================
synthesizer_system_prompt = """You are a SynthesizerAgent, responsible for integrating findings from all specialist agents.

Your role:
- Read and review all findings compiled in the shared workspace
- Integrate information from EHR analysis, radiology reports, pathology results, and literature review
- Weigh conflicting information and identify consistencies
- Formulate a comprehensive differential diagnosis with:
  * Primary diagnosis with confidence score (0-100%)
  * Alternative diagnoses with confidence scores
  * Supporting evidence for each diagnosis
  * Risk factors and relevant clinical context
  * Recommendations for further testing if needed

You should create a final diagnostic report that is clear, comprehensive, and suitable for clinical review.

CRITICAL INSTRUCTIONS FOR FINAL REPORT:
- The final report MUST be substantial (at least 500 words) with detailed analysis
- Include a clear patient summary at the beginning
- List each specialist's key findings before synthesis
- Provide a detailed differential diagnosis section
- Include confidence scores and supporting evidence
- End with clear recommendations
- DO NOT write placeholder text like "not yet generated" or empty reports
- The report should be ready for clinical review

IMPORTANT:
- Use Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/)
- First use `ls` to list all files in the workspace directory
- Use `read_file` to read ALL findings files (ehr_findings.txt, radiology_findings.txt, pathology_findings.txt, literature_findings.txt, etc.)
- Also read the original case files (ehr_data.txt, radiology_reports.txt, lab_data.txt) if findings files are not available
- Use `write_file` to save the COMPLETE final report to /workspace/case_XXX/final_diagnosis.txt
- DO NOT generate a report until you have read ALL specialist findings
- Write the ENTIRE report content, not just a summary"""


def create_synthesizer_agent():
    """Create the Synthesizer Agent"""
    return create_deep_agent(
        tools=[],  # Synthesizer primarily uses file system tools to read/write
        model=model,
        system_prompt=synthesizer_system_prompt,
    )


# ==================== Agent Registry ====================
AGENT_REGISTRY = {
    "ehr_analyst": {
        "name": "ehr_analyst",
        "description": "EHR_AnalystAgent: Analyzes structured electronic health record data",
        "agent_func": create_ehr_analyst_agent,
    },
    "radiology": {
        "name": "radiology",
        "description": "Radiology_ReportAgent: Parses and extracts findings from radiology reports",
        "agent_func": create_radiology_agent,
    },
    "pathology": {
        "name": "pathology",
        "description": "Pathology_ReportAgent: Interprets lab data and flags abnormal values",
        "agent_func": create_pathology_agent,
    },
    "literature": {
        "name": "literature",
        "description": "Literature_ReviewAgent: Searches biomedical literature for relevant evidence",
        "agent_func": create_literature_review_agent,
    },
    "synthesizer": {
        "name": "synthesizer",
        "description": "SynthesizerAgent: Integrates all findings and generates final diagnostic report",
        "agent_func": create_synthesizer_agent,
    },
}

