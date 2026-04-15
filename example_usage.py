"""
Example Usage - How to Provide Input to the Consultation System

This file shows different ways to provide input to the consultation agent system.
"""
from consultation_system import ConsultationSystem


def example_1_simple_case():
    """Example 1: Simple case with just patient presentation"""
    
    consultation_system = ConsultationSystem()
    
    result = consultation_system.process_case(
        patient_presentation="""
        Patient: 35-year-old female
        Chief Complaint: Persistent headache for 2 weeks
        
        History:
        - Headache is throbbing, worsens in morning
        - Associated with photophobia and nausea
        - No fever or neck stiffness
        - History of migraines
        """
    )
    
    print(f"Case ID: {result['case_id']}")
    print(f"Report saved to: {result['final_report_path']}")


def example_2_full_case():
    """Example 2: Full case with all data types"""
    
    consultation_system = ConsultationSystem()
    
    result = consultation_system.process_case(
        patient_presentation="""
        Patient: 60-year-old male
        Chief Complaint: Abdominal pain and weight loss
        
        History of Present Illness:
        - Abdominal pain for 3 months, worsening
        - Unintentional weight loss of 15 lbs
        - Loss of appetite
        - Family history of colon cancer
        """,
        
        ehr_data="""
        Vital Signs:
        - BP: 140/90 mmHg
        - HR: 88 bpm
        - Temp: 98.4°F
        - Weight: 165 lbs (down from 180 lbs)
        
        Past Medical History:
        - Hypertension
        - Type 2 Diabetes
        """,
        
        radiology_reports="""
        CT SCAN OF ABDOMEN:
        - Mass in ascending colon
        - Liver shows multiple lesions
        - No obvious metastases in other organs
        """,
        
        lab_data="""
        Complete Blood Count:
        - Hemoglobin: 10.2 g/dL (low)
        - WBC: 8.5 (normal)
        
        Liver Function Tests:
        - ALT: 85 U/L (elevated)
        - AST: 92 U/L (elevated)
        - Bilirubin: 1.8 mg/dL (elevated)
        
        Tumor Markers:
        - CEA: 25.5 ng/mL (elevated)
        """
    )
    
    print(f"Case processed: {result['case_id']}")
    if result['final_diagnosis']:
        print("\nFinal Diagnosis:")
        print(result['final_diagnosis'][:500] + "...")


def example_3_programmatic_input():
    """Example 3: Load data from files or variables"""
    
    # You can load data from files, databases, APIs, etc.
    patient_data = {
        "presentation": open("patient_presentation.txt").read() if "patient_presentation.txt" else "",
        "ehr": open("ehr_data.txt").read() if "ehr_data.txt" else None,
        "radiology": open("radiology.txt").read() if "radiology.txt" else None,
        "labs": open("lab_results.txt").read() if "lab_results.txt" else None,
    }
    
    consultation_system = ConsultationSystem()
    
    result = consultation_system.process_case(
        patient_presentation=patient_data["presentation"],
        ehr_data=patient_data.get("ehr"),
        radiology_reports=patient_data.get("radiology"),
        lab_data=patient_data.get("labs"),
    )
    
    return result


def example_4_interactive_input():
    """Example 4: Interactive input from user"""
    
    print("=" * 80)
    print("CONSULTATION MULTI-AGENT SYSTEM - Case Input")
    print("=" * 80)
    print()
    
    # Get patient presentation
    print("Enter Patient Presentation:")
    print("(Press Enter twice when done)")
    presentation_lines = []
    while True:
        line = input()
        if not line and presentation_lines and not presentation_lines[-1]:
            break
        presentation_lines.append(line)
    patient_presentation = "\n".join(presentation_lines)
    
    # Optional: Get EHR data
    print("\nEnter EHR Data (optional, press Enter twice to skip):")
    ehr_lines = []
    while True:
        line = input()
        if not line and ehr_lines and not ehr_lines[-1]:
            break
        ehr_lines.append(line)
    ehr_data = "\n".join(ehr_lines) if ehr_lines and ehr_lines[0] else None
    
    # Optional: Get radiology reports
    print("\nEnter Radiology Reports (optional, press Enter twice to skip):")
    rad_lines = []
    while True:
        line = input()
        if not line and rad_lines and not rad_lines[-1]:
            break
        rad_lines.append(line)
    radiology_reports = "\n".join(rad_lines) if rad_lines and rad_lines[0] else None
    
    # Optional: Get lab data
    print("\nEnter Lab Data (optional, press Enter twice to skip):")
    lab_lines = []
    while True:
        line = input()
        if not line and lab_lines and not lab_lines[-1]:
            break
        lab_lines.append(line)
    lab_data = "\n".join(lab_lines) if lab_lines and lab_lines[0] else None
    
    # Process the case
    consultation_system = ConsultationSystem()
    
    print("\n" + "=" * 80)
    print("Processing case...")
    print("=" * 80)
    
    result = consultation_system.process_case(
        patient_presentation=patient_presentation,
        ehr_data=ehr_data,
        radiology_reports=radiology_reports,
        lab_data=lab_data,
    )
    
    print(f"\n✓ Case processed: {result['case_id']}")
    print(f"✓ Workspace: {result['workspace_path']}")
    
    if result['final_diagnosis']:
        print("\n" + "=" * 80)
        print("FINAL DIAGNOSTIC REPORT")
        print("=" * 80)
        print(result['final_diagnosis'])
        print(f"\n✓ Report saved to: {result.get('final_report_path', 'N/A')}")
    
    return result


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        mode = sys.argv[1]
        
        if mode == "interactive":
            example_4_interactive_input()
        elif mode == "simple":
            example_1_simple_case()
        elif mode == "full":
            example_2_full_case()
        else:
            print(f"Unknown mode: {mode}")
            print("Usage: python example_usage.py [interactive|simple|full]")
    else:
        # Default: show interactive example
        print("Running interactive example...")
        print("For other examples, use:")
        print("  python example_usage.py interactive  # Interactive input")
        print("  python example_usage.py simple       # Simple case")
        print("  python example_usage.py full          # Full case with all data")
        print()
        example_4_interactive_input()

