# AIE111 Study Assistant

ATHAR Initiative · Week 5 Lab · Alaa Hussien Ahmed

This command-line assistant answers questions about probability using AIE111 course notes and calls a Python tool for a fixed conditional probability example.

## Run on Windows

From the project folder in PowerShell, install the dependencies and enter your API key when prompted.

```powershell
py -m pip install -r requirements.txt
$env:OPENAI_API_KEY = Read-Host "OpenAI API key" -MaskInput
py assistant.py
```

Use PowerShell 7 for the masked prompt. The program accepts one question per run and uses GPT-4.1 mini. Keep the API key in your local environment.

## Example questions

- **Retrieval:** Why do we use normalization? Explain using the numerical example in the notes.
- **Tool calling:** Calculate P(Cavity | Toothache) and P(No Cavity | Toothache) using the practice dental table. The expected results are 0.60 and 0.40.

## Project files

- `assistant.py` runs the CLI, calls the model, and dispatches the calculation tool.
- `retrieval.py` ranks paragraphs by keyword overlap.
- `course_notes.txt` contains the passages used for retrieval.
- `probability_tools.py` sums over Catch and normalizes the Cavity weights.
