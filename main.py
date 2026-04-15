"""
Consultation Multi-Agent System - Main Entry Point

This implements a hierarchical, supervisor-based Multi-Agent System (MAS) 
for complex medical diagnosis consultation.
"""
import os
from dotenv import load_dotenv
from consultation_system import ConsultationSystem

load_dotenv()


def main():
    """Main entry point for the Consultation System"""
    
    # Create the consultation system
    consultation_system = ConsultationSystem()
    
    # Example case: Patient presentation
    patient_presentation = """
    Patient: 45-year-old male
    Chief Complaint: Chest pain and shortness of breath for 3 days
    
    History of Present Illness:
    - Chest pain described as pressure-like, radiating to left arm
    - Shortness of breath worsening with exertion
    - Associated with nausea and diaphoresis
    - No history of similar episodes
    
    Past Medical History:
    - Hypertension (controlled with medication)
    - Type 2 Diabetes
    - Family history of coronary artery disease
    
    Current Medications:
    - Lisinopril 10mg daily
    - Metformin 1000mg twice daily
    """
    
    # Example EHR data (structured)
    ehr_data = """
    Vital Signs:
    - BP: 150/95 mmHg
    - HR: 98 bpm
    - RR: 22/min
    - Temp: 98.6°F
    - O2 Sat: 94% on room air
    
    Recent Lab Results:
    - Troponin I: 2.5 ng/mL (elevated)
    - CK-MB: 15 ng/mL (elevated)
    - BNP: 450 pg/mL (elevated)
    
    Medications:
    - Lisinopril 10mg daily (since 2020)
    - Metformin 1000mg BID (since 2018)
    
    Allergies:
    - None known
    """
    
    # Example radiology reports
    radiology_reports = """
    CHEST X-RAY:
    - Heart size: Normal
    - Lungs: Clear bilaterally
    - No acute cardiopulmonary abnormalities
    
    ECHOCARDIOGRAM:
    - Ejection fraction: 50%
    - Regional wall motion abnormality in anterior wall
    - Mild mitral regurgitation
    
    CARDIAC CATHETERIZATION:
    - 90% stenosis in LAD (Left Anterior Descending artery)
    - 70% stenosis in RCA (Right Coronary Artery)
    - Normal left ventricular function
    """
    
    # Example lab data
    lab_data = """
    Complete Blood Count:
    - WBC: 8.5 (normal)
    - Hemoglobin: 14.2 g/dL (normal)
    - Platelets: 250,000 (normal)
    
    Cardiac Markers:
    - Troponin I: 2.5 ng/mL (elevated, normal <0.04)
    - CK-MB: 15 ng/mL (elevated, normal <5)
    - BNP: 450 pg/mL (elevated, normal <100)
    
    Lipid Panel:
    - Total Cholesterol: 220 mg/dL (elevated)
    - LDL: 150 mg/dL (elevated)
    - HDL: 45 mg/dL (normal)
    - Triglycerides: 180 mg/dL (elevated)
    """
    
    print("=" * 80)
    print("CONSULTATION MULTI-AGENT SYSTEM")
    print("Complex Diagnosis Consultation")
    print("=" * 80)
    print()
    
    # Process the case
    result = consultation_system.process_case(
        patient_presentation=patient_presentation,
        ehr_data=ehr_data,
        radiology_reports=radiology_reports,
        lab_data=lab_data,
        case_id="demo_001"
    )
    
    print("\n" + "=" * 80)
    print("CASE PROCESSING COMPLETE")
    print("=" * 80)
    print(f"\nCase ID: {result['case_id']}")
    print(f"Workspace: {result['workspace_path']}")
    
    # Display final diagnosis if available
    if result['final_diagnosis']:
        print("\n" + "=" * 80)
        print("FINAL DIAGNOSTIC REPORT")
        print("=" * 80)
        print(result['final_diagnosis'])
        
        # Ensure report is saved to file
        if 'final_report_path' in result:
            print(f"\n✓ Final report saved to: {result['final_report_path']}")
        else:
            # Explicitly save the report if not already saved
            report_path = consultation_system.save_final_report(
                result['case_id'], 
                result['final_diagnosis']
            )
            print(f"\n✓ Final report saved to: {report_path}")
    else:
        print("\nNote: Final diagnosis report may still be in progress.")
        print("Check the workspace directory for all findings.")
        
        # Check if report exists in workspace and save it
        case_dir = consultation_system.workspace / f"case_{result['case_id']}"
        final_report_file = case_dir / "final_diagnosis.txt"
        if final_report_file.exists():
            print(f"\n✓ Found final report in workspace, ensuring it's properly saved...")
            with open(final_report_file, "r") as f:
                report_content = f.read()
            report_path = consultation_system.save_final_report(
                result['case_id'],
                report_content
            )
            print(f"✓ Final report saved to: {report_path}")
    
    # Display specialist findings summary
    if result['specialist_findings']:
        print("\n" + "=" * 80)
        print("SPECIALIST FINDINGS SUMMARY")
        print("=" * 80)
        for finding_name, finding_content in result['specialist_findings'].items():
            print(f"\n[{finding_name}]")
            print("-" * 80)
            print(finding_content[:500] + "..." if len(finding_content) > 500 else finding_content)


if __name__ == "__main__":
    main()