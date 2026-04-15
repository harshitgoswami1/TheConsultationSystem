# How to Provide Input to the Consultation System

There are several ways to provide input to the consultation multi-agent system:

## Method 1: Edit main.py (Quick Testing)

Edit the example data in `main.py` and run:

```bash
python main.py
```

Simply modify the variables in the `main()` function:
- `patient_presentation` - Required
- `ehr_data` - Optional
- `radiology_reports` - Optional  
- `lab_data` - Optional

## Method 2: Programmatic Usage

```python
from consultation_system import ConsultationSystem

# Create the system
consultation_system = ConsultationSystem()

# Process a case
result = consultation_system.process_case(
    patient_presentation="Patient: 45-year-old male with chest pain...",
    ehr_data="Vital signs: BP 150/95...",  # Optional
    radiology_reports="X-ray findings...",  # Optional
    lab_data="Blood work results...",  # Optional
    case_id="case_001"  # Optional, auto-generated if not provided
)

# Access results
print(result['final_diagnosis'])
print(result['final_report_path'])
print(result['specialist_findings'])
```

## Method 3: Interactive Input

Use the interactive example:

```bash
python example_usage.py interactive
```

This will prompt you to enter:
1. Patient presentation (required)
2. EHR data (optional)
3. Radiology reports (optional)
4. Lab data (optional)

## Method 4: Load from Files

```python
from consultation_system import ConsultationSystem
from pathlib import Path

# Load data from files
patient_presentation = Path("patient_presentation.txt").read_text()
ehr_data = Path("ehr_data.txt").read_text() if Path("ehr_data.txt").exists() else None
radiology_reports = Path("radiology.txt").read_text() if Path("radiology.txt").exists() else None
lab_data = Path("labs.txt").read_text() if Path("labs.txt").exists() else None

# Process
consultation_system = ConsultationSystem()
result = consultation_system.process_case(
    patient_presentation=patient_presentation,
    ehr_data=ehr_data,
    radiology_reports=radiology_reports,
    lab_data=lab_data,
)
```

## Method 5: Load from Dictionary/JSON

```python
import json
from consultation_system import ConsultationSystem

# Load from JSON file
with open("case_data.json", "r") as f:
    case_data = json.load(f)

consultation_system = ConsultationSystem()
result = consultation_system.process_case(
    patient_presentation=case_data["presentation"],
    ehr_data=case_data.get("ehr"),
    radiology_reports=case_data.get("radiology"),
    lab_data=case_data.get("labs"),
)
```

## Required Input Format

### Patient Presentation (Required)
Must include:
- Patient demographics (age, gender)
- Chief complaint
- History of present illness
- Past medical history
- Current medications
- Any other relevant clinical information

### EHR Data (Optional)
Structured or unstructured EHR information:
- Vital signs
- Medical history
- Medications
- Allergies
- Previous lab results

### Radiology Reports (Optional)
Text from radiology reports:
- X-rays
- CT scans
- MRIs
- Other imaging studies

### Lab Data (Optional)
Laboratory test results:
- Blood work
- Urine analysis
- Pathology results
- Reference ranges

## Output

The system returns a dictionary with:
- `case_id`: Unique identifier for the case
- `final_diagnosis`: The complete diagnostic report
- `final_report_path`: Path to saved report file
- `specialist_findings`: Dictionary of findings from each specialist
- `workspace_path`: Path to case workspace directory

## Examples

See `example_usage.py` for complete examples of different input methods.

