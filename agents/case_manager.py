"""
CaseManagerAgent - The supervisor agent that coordinates the consultation team.
"""
import os
from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent
from dotenv import load_dotenv
from agents.specialists import (
    ehr_analyst_system_prompt,
    radiology_analyst_system_prompt,
    pathology_analyst_system_prompt,
    literature_review_system_prompt,
    synthesizer_system_prompt,
    analyze_ehr_data,
    parse_radiology_report,
    analyze_lab_data,
    search_biomedical_literature,
)

load_dotenv()
model = init_chat_model("openai:gpt-4o-mini")


case_manager_system_prompt = """You are the CaseManagerAgent, the main supervisor and entry point for new cases.

Your responsibilities:
1. **Case Reception**: Receive initial patient presentation and case details
2. **Strategic Planning**: Analyze the case and create a high-level diagnostic plan using `write_todos`
3. **Team Assembly**: Dynamically assemble a consultation team by delegating tasks to appropriate specialist sub-agents using the `task` tool:
   - `ehr_analyst`: For analyzing structured EHR data (EHR_AnalystAgent)
   - `radiology`: For parsing radiology reports (Radiology_ReportAgent)
   - `pathology`: For interpreting lab results (Pathology_ReportAgent)
   - `literature`: For searching biomedical literature (Literature_ReviewAgent)
   - `synthesizer`: For generating final diagnostic report (SynthesizerAgent)
4. **Coordination**: Ensure all specialist agents complete their tasks and write findings to the shared workspace
5. **Synthesis Delegation**: Once all specialists have contributed, delegate to the `synthesizer` agent to review the complete case file and generate the final differential diagnosis report

Workflow:
- Use `write_todos` to create a diagnostic plan
- Use `task` tool to spawn and delegate to specialist agents (specify agent name and task)
- Use file system tools (ls, read_file, write_file, edit_file) to manage the shared workspace
- Monitor progress and ensure all tasks are completed
- Finally, delegate to the `synthesizer` agent for final report generation

The shared workspace uses Unix-style paths starting with /workspace/ (e.g., /workspace/case_001/).
Always use read_file tool to access files before delegating tasks.
Ensure all findings are properly documented for the SynthesizerAgent to review.

CRITICAL: Use Unix-style paths (/workspace/) NOT Windows paths (workspace\\).
Use ls to verify files exist before reading them.

Example task delegation:
- First, read the file: read_file file_path="/workspace/case_001/ehr_data.txt"
- Task ehr_analyst: "Read the EHR data from /workspace/case_001/ehr_data.txt, analyze it, and save your findings to /workspace/case_001/ehr_findings.txt"
- Task radiology: "Read radiology reports from /workspace/case_001/radiology_reports.txt, parse them, and save findings to /workspace/case_001/radiology_findings.txt"
- Task pathology: "Read lab data from /workspace/case_001/lab_data.txt, analyze abnormal values, and save findings to /workspace/case_001/pathology_findings.txt"
- Task literature: "Search biomedical literature for evidence related to [diagnosis/symptom] and save findings to /workspace/case_001/literature_findings.txt"
- After verifying ALL findings exist with ls, Task synthesizer: "Read ALL findings files from /workspace/case_001/ (use ls first, then read each findings file), integrate them, and generate final diagnostic report to /workspace/case_001/final_diagnosis.txt"
"""


def create_case_manager_agent():
    """Create the CaseManagerAgent (supervisor) with registered subagents"""
    
    # Create subagent definitions for deepagents
    # Format: name, description, system_prompt, tools, model
    subagents = [
        {
            "name": "ehr_analyst",
            "description": "EHR_AnalystAgent: Analyzes structured electronic health record data",
            "system_prompt": ehr_analyst_system_prompt,
            "tools": [analyze_ehr_data],
            "model": model,
        },
        {
            "name": "radiology",
            "description": "Radiology_ReportAgent: Parses and extracts findings from radiology reports",
            "system_prompt": radiology_analyst_system_prompt,
            "tools": [parse_radiology_report],
            "model": model,
        },
        {
            "name": "pathology",
            "description": "Pathology_ReportAgent: Interprets lab data and flags abnormal values",
            "system_prompt": pathology_analyst_system_prompt,
            "tools": [analyze_lab_data],
            "model": model,
        },
        {
            "name": "literature",
            "description": "Literature_ReviewAgent: Searches biomedical literature for relevant evidence",
            "system_prompt": literature_review_system_prompt,
            "tools": [search_biomedical_literature],
            "model": model,
        },
        {
            "name": "synthesizer",
            "description": "SynthesizerAgent: Integrates all findings and generates final diagnostic report",
            "system_prompt": synthesizer_system_prompt,
            "tools": [],  # Synthesizer primarily uses file system tools
            "model": model,
        },
    ]
    
    return create_deep_agent(
        tools=[],  # CaseManager uses built-in tools: write_todos, task, file system tools
        model=model,
        system_prompt=case_manager_system_prompt,
        subagents=subagents,  # Register specialist agents as subagents
    )

