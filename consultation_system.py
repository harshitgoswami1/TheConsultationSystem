"""
Consultation Multi-Agent System
Main entry point for the hierarchical, supervisor-based MAS for complex diagnosis.
"""
import os
from pathlib import Path
from typing import Dict, Any, Optional
from agents.case_manager import create_case_manager_agent

# Create workspace directory if it doesn't exist
WORKSPACE_DIR = Path("./workspace")
WORKSPACE_DIR.mkdir(exist_ok=True)


class ConsultationSystem:
    """
    The Consultation Multi-Agent System for complex medical diagnosis.
    
    This system implements a hierarchical, supervisor-based MAS that models
    the workflow of a clinical team consultation.
    """
    
    def __init__(self):
        """Initialize the consultation system"""
        # Case manager includes all specialist subagents registered
        self.case_manager = create_case_manager_agent()
        self.workspace = WORKSPACE_DIR
    
    def process_case(
        self, 
        patient_presentation: str,
        ehr_data: Optional[str] = None,
        radiology_reports: Optional[str] = None,
        lab_data: Optional[str] = None,
        case_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Process a new case through the consultation system.
        
        Args:
            patient_presentation: Initial patient presentation and symptoms
            ehr_data: Optional structured EHR data
            radiology_reports: Optional radiology report text
            lab_data: Optional lab test results
            case_id: Optional case identifier
            
        Returns:
            Dictionary containing the final diagnostic report and workflow results
        """
        # Generate case ID if not provided
        if case_id is None:
            import uuid
            case_id = str(uuid.uuid4())[:8]
        
        case_dir = self.workspace / f"case_{case_id}"
        case_dir.mkdir(exist_ok=True)
        
        # Write initial case information to workspace
        case_info = {
            "case_id": case_id,
            "patient_presentation": patient_presentation,
            "ehr_data": ehr_data,
            "radiology_reports": radiology_reports,
            "lab_data": lab_data,
        }
        
        # Also save to actual filesystem for backup/access
        case_info_file = case_dir / "case_info.txt"
        with open(case_info_file, "w", encoding="utf-8") as f:
            f.write(f"Case ID: {case_id}\n\n")
            f.write(f"Patient Presentation:\n{patient_presentation}\n\n")
            if ehr_data:
                f.write(f"EHR Data Available: Yes\n")
            if radiology_reports:
                f.write(f"Radiology Reports Available: Yes\n")
            if lab_data:
                f.write(f"Lab Data Available: Yes\n")
        
        # Backup files to actual filesystem
        if ehr_data:
            ehr_file = case_dir / "ehr_data.txt"
            with open(ehr_file, "w", encoding="utf-8") as f:
                f.write(ehr_data)
        
        if radiology_reports:
            rad_file = case_dir / "radiology_reports.txt"
            with open(rad_file, "w", encoding="utf-8") as f:
                f.write(radiology_reports)
        
        if lab_data:
            lab_file = case_dir / "lab_data.txt"
            with open(lab_file, "w", encoding="utf-8") as f:
                f.write(lab_data)
        
        # Use Unix-style paths for deepagents virtual file system
        workspace_path = f"/workspace/case_{case_id}"
        
        # Prepare the case manager prompt with all available information
        # The agent will write files using write_file tool to make them accessible
        case_manager_prompt = f"""
You have received a new case for consultation. Your task is to:

1. Write the case data files to the workspace using write_file tool
2. Analyze the initial patient presentation
3. Create a diagnostic plan
4. Delegate analysis tasks to the appropriate specialist agents
5. Once all specialists complete their work, delegate to the SynthesizerAgent

Case Information:
- Case ID: {case_id}
- Patient Presentation: {patient_presentation}

FIRST STEP - Write case data files to workspace:
You MUST first write all case data files to the workspace directory using the write_file tool so they are accessible to specialist agents.

Use write_file to create these files:
"""
        
        # Prepare file contents for agent to write
        files_to_write = []
        
        if ehr_data:
            case_manager_prompt += f"\n- {workspace_path}/ehr_data.txt (contains EHR data)"
            files_to_write.append((f"{workspace_path}/ehr_data.txt", ehr_data))
        
        if radiology_reports:
            case_manager_prompt += f"\n- {workspace_path}/radiology_reports.txt (contains radiology reports)"
            files_to_write.append((f"{workspace_path}/radiology_reports.txt", radiology_reports))
        
        if lab_data:
            case_manager_prompt += f"\n- {workspace_path}/lab_data.txt (contains lab data)"
            files_to_write.append((f"{workspace_path}/lab_data.txt", lab_data))
        
        case_manager_prompt += f"""

Available Data Files (write these first):
"""
        
        # Include file contents in prompt for agent to write
        for file_path, file_content in files_to_write:
            case_manager_prompt += f"\n--- FILE: {file_path} ---\n{file_content}\n--- END FILE ---\n"
        
        case_manager_prompt += f"""

Workflow:
1. FIRST: Write all case data files listed above to {workspace_path}/ using write_file tool
2. Verify files are written by using ls on {workspace_path}/
3. Review the case information by reading the files from {workspace_path}/
4. Create a diagnostic plan using write_todos
5. Delegate to specialist agents using the task tool. Available specialists:
   - ehr_analyst: For analyzing EHR data from {workspace_path}/ehr_data.txt
   - radiology: For parsing radiology reports from {workspace_path}/radiology_reports.txt
   - pathology: For analyzing lab data from {workspace_path}/lab_data.txt
   - literature: For searching biomedical literature
6. IMPORTANT: Wait for ALL specialists to complete and write their findings before proceeding
7. Monitor that all specialists write their findings to: {workspace_path}/
8. Use `ls` to check {workspace_path}/ and verify all findings are present before delegating to synthesizer
9. Once ALL specialist findings are confirmed, use the task tool to spawn the synthesizer agent
10. Instruct the synthesizer to read ALL findings from {workspace_path}/ and generate the final diagnostic report
11. Save the final report to: {workspace_path}/final_diagnosis.txt

IMPORTANT REMINDERS:
- FIRST write all case data files using write_file before delegating tasks
- Use Unix-style paths: {workspace_path}/filename.txt (NOT Windows paths)
- Always verify files exist using ls before reading
- Verify all specialist findings are written using `ls` before delegating to synthesizer
- Do NOT generate final diagnosis until all specialist agents have completed their work

Begin by writing the case data files to the workspace, then reviewing them and creating your diagnostic plan.
"""
        
        # Invoke the case manager to process the case
        print(f"Processing case {case_id}...")
        print(f"Case Manager is analyzing and delegating tasks...\n")
        
        result = self.case_manager.invoke({
            "messages": [{"role": "user", "content": case_manager_prompt}]
        })
        
        # Debug: Print what the case manager returned
        print("\n[DEBUG] Case Manager Result:")
        if isinstance(result, dict):
            print(f"  - Result keys: {list(result.keys())}")
            if 'messages' in result:
                print(f"  - Number of messages: {len(result['messages'])}")
                if result['messages']:
                    last_msg = result['messages'][-1]
                    print(f"  - Last message type: {type(last_msg).__name__}")
                    content = str(getattr(last_msg, 'content', ''))
                    print(f"  - Last message preview: {content[:300] if content else 'Empty'}...")
            if 'files' in result:
                print(f"  - Files in result: {list(result.get('files', {}).keys())}")
        print()
        
        # Try to read the final diagnosis if it exists
        final_report_file = case_dir / "final_diagnosis.txt"
        final_report = None
        if final_report_file.exists():
            with open(final_report_file, "r", encoding="utf-8") as f:
                content = f.read()
                # Only use if it's meaningful content (not just placeholder)
                if content and len(content.strip()) > 50 and "not yet generated" not in content.lower():
                    final_report = content
        
        # Collect all findings
        findings = {}
        for file in case_dir.glob("*.txt"):
            if file.name not in ["case_info.txt", "final_diagnosis.txt"]:
                with open(file, "r", encoding="utf-8") as f:
                    findings[file.stem] = f.read()
        
        # Only save final report if we have meaningful content
        if final_report:
            final_report_path = self.save_final_report(case_id, final_report)
        else:
            final_report_path = final_report_file
        
        return {
            "case_id": case_id,
            "case_manager_result": result,
            "final_diagnosis": final_report,
            "final_report_path": str(final_report_path),
            "specialist_findings": findings,
            "workspace_path": str(case_dir),
        }
    
    def save_final_report(self, case_id: str, report_content: Optional[str] = None) -> Path:
        """
        Save the final diagnostic report to a file.
        
        Args:
            case_id: The case identifier
            report_content: Optional report content to save. If None, reads from workspace.
            
        Returns:
            Path to the saved report file
        """
        case_dir = self.workspace / f"case_{case_id}"
        final_report_file = case_dir / "final_diagnosis.txt"
        
        # If no content provided, try to read from workspace
        if report_content is None:
            if final_report_file.exists():
                with open(final_report_file, "r", encoding="utf-8") as f:
                    existing_content = f.read()
                    # Check if file already has meaningful content (not just headers or placeholder)
                    if existing_content and len(existing_content.strip()) > 100:
                        # File already has a proper report, don't overwrite
                        return final_report_file
                    report_content = existing_content
            else:
                report_content = "Final diagnostic report not yet generated."
        
        # Check if content is just placeholder or empty
        placeholder_texts = [
            "Final diagnostic report not yet generated.",
            "Final diagnostic report not yet generated",
        ]
        
        is_placeholder = any(
            report_content.strip() == placeholder.strip() 
            for placeholder in placeholder_texts
        ) or len(report_content.strip()) < 50
        
        # If placeholder or too short, don't write headers
        if is_placeholder:
            with open(final_report_file, "w", encoding="utf-8") as f:
                f.write(report_content)
            return final_report_file
        
        # Check if headers already exist in the content
        header_marker = "FINAL DIAGNOSTIC REPORT - Case ID:"
        has_headers = header_marker in report_content
        
        # Save the report to file
        with open(final_report_file, "w", encoding="utf-8") as f:
            if not has_headers:
                f.write("=" * 80 + "\n")
                f.write(f"FINAL DIAGNOSTIC REPORT - Case ID: {case_id}\n")
                f.write("=" * 80 + "\n\n")
            f.write(report_content)
            if not report_content.endswith("\n"):
                f.write("\n")
        
        return final_report_file
    
    def get_case_summary(self, case_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve summary and findings for a processed case.
        
        Args:
            case_id: The case identifier
            
        Returns:
            Dictionary with case summary and findings, or None if case not found
        """
        case_dir = self.workspace / f"case_{case_id}"
        if not case_dir.exists():
            return None
        
        summary = {
            "case_id": case_id,
            "workspace_path": str(case_dir),
            "files": []
        }
        
        # Read all files in case directory
        for file in case_dir.glob("*.txt"):
            with open(file, "r") as f:
                summary["files"].append({
                    "name": file.name,
                    "content": f.read()
                })
        
        return summary


# Convenience function for easy access
def create_consultation_system():
    """Create and return a new ConsultationSystem instance"""
    return ConsultationSystem()

