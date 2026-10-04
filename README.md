# Rule-Based Expert System

A beginner-friendly **AI college mini-project** implemented in Python. The project demonstrates how a classic rule-based expert system stores facts, applies IF-THEN rules, performs forward chaining, and records an inference/reasoning path.

> **Educational disclaimer:** The included health/symptom knowledge base is only a classroom demonstration. It is **not a medical diagnosis system** and must not be used to make medical decisions.

## Project Objective

The system:

- Maintains a facts base.
- Maintains a knowledge base of IF-THEN rules.
- Accepts user-selected symptoms/facts.
- Uses a dynamic forward-chaining engine.
- Supports multi-step inference.
- Logs every rule fired and its conditions.
- Provides a simple Tkinter GUI.
- Includes automated tests for the inference engine.

## Features

### Facts Base

The GUI includes these initial facts:

- fever
- cough
- sore_throat
- body_pain
- headache
- fatigue

Users can select facts, add them to the current facts base, and clear them.

Duplicate facts are automatically ignored.

### Rule Base

Rules are represented using the `Rule` class:

```python
Rule(("fever", "cough"), "possible_flu")
```

This means:

```text
IF fever AND cough
THEN possible_flu
```

Rules can be added or edited in `knowledge_base.py`.

### Forward Chaining

Forward chaining starts with known facts and repeatedly checks the rules.

For every rule:

1. Check whether all rule conditions are present.
2. Fire the rule when all conditions are satisfied.
3. Add the conclusion to the facts.
4. Continue checking rules until no new fact is produced.

The engine remembers rules that have already fired, preventing unnecessary repeated firing and infinite loops.

## Multi-Step Inference

Example input:

```text
fever
cough
sore_throat
```

The engine can infer:

```text
Step 1:
fever AND cough -> possible_flu

Step 2:
possible_flu AND sore_throat -> flu

Step 3:
flu -> recommend_rest
```

The inference depth is **not hardcoded**. The engine continues until it reaches a stable state where no new facts can be produced.

## Example Additional Chain

If the user enters:

```text
fever
cough
sore_throat
body_pain
```

The system can additionally reach:

```text
flu
recommend_rest
recommend_doctor
seek_medical_advice
```

because:

```text
flu AND body_pain -> recommend_doctor
recommend_doctor -> seek_medical_advice
```

## Project Structure

```text
rule_based_expert_system/
│
├── main.py
├── rule_engine.py
├── knowledge_base.py
├── gui.py
├── test_rule_engine.py
├── README.md
└── requirements.txt
```

### File responsibilities

- `main.py` — application entry point.
- `rule_engine.py` — `Rule` and `RuleEngine` classes; contains the core AI logic.
- `knowledge_base.py` — example facts and IF-THEN rules.
- `gui.py` — Tkinter user interface; calls the engine but does not contain inference logic.
- `test_rule_engine.py` — automated tests.
- `README.md` — project documentation.
- `requirements.txt` — dependency information.

## Technologies Used

- Python 3.x
- Tkinter
- Python `dataclasses`
- Python `typing`
- Python `unittest`

No external AI API is used.

No ChatGPT, Gemini, OpenAI, or other generative AI API is used by the application.

## How the Expert System Works

The architecture is separated into three major layers:

```text
                USER
                  |
                  v
          +---------------+
          |  Tkinter GUI  |
          +---------------+
                  |
                  v
          +---------------+
          |  Rule Engine  |
          | Forward Chain |
          +---------------+
                  |
          +-------+-------+
          |               |
          v               v
      Facts Base      Knowledge Base
```

The GUI collects input and sends facts to `RuleEngine.infer()`.

The rule engine performs the actual reasoning.

## How to Run

### 1. Open a terminal

Go to the project folder:

```bash
cd rule_based_expert_system
```

### 2. Check Python

```bash
python --version
```

Python 3.x is recommended.

### 3. Install dependencies

There are no third-party dependencies.

You can optionally run:

```bash
python -m pip install -r requirements.txt
```

### 4. Run the GUI

```bash
python main.py
```

On Windows, if `python` is not recognized, use:

```bash
py main.py
```

## Example Input and Output

Select:

```text
fever
cough
sore_throat
```

Click **Add Selected Facts**, then **RUN INFERENCE**.

Expected reasoning:

```text
INITIAL FACTS
✓ cough
✓ fever
✓ sore_throat

INFERENCE STEPS
1. Rule fired:
   fever AND cough → possible_flu
2. Rule fired:
   possible_flu AND sore_throat → flu
3. Rule fired:
   flu → recommend_rest

FINAL CONCLUSIONS
→ possible_flu
→ flu
→ recommend_rest
```

## Testing

Run:

```bash
python -m unittest -v
```

or on Windows:

```bash
py -m unittest -v
```

The tests cover:

1. Single-step inference.
2. Multi-step inference.
3. Multiple conclusions.
4. No matching rules.
5. Duplicate facts.
6. Chaining until no new facts are produced.
7. Prevention of repeated rule firing.
8. Invalid rule handling.

## Input Validation

The project handles:

- Empty fact selection.
- Duplicate facts.
- Invalid/empty rules.
- No triggered rules.
- Repeated inference attempts.
- Rules with missing conditions.

User-facing problems are displayed with Tkinter message boxes rather than causing the GUI to crash.

## Future Improvements

Possible extensions for a larger project:

1. Add a rule editor directly inside the GUI.
2. Store rules in JSON or SQLite.
3. Add backward chaining.
4. Add rule priorities/confidence scores.
5. Add explanation for why a conclusion was not reached.
6. Add multiple expert domains such as troubleshooting or agriculture.
7. Add a graphical inference-tree visualization.
8. Add export of the inference log to a text/PDF report.
9. Add user-defined facts and rules.
10. Add a database-backed knowledge base.

## Educational Disclaimer

This project is designed to demonstrate **Artificial Intelligence concepts**, especially knowledge representation, IF-THEN rules, forward chaining, and explainable reasoning.

The health/symptom example is intentionally simplified. It is **not a medical diagnosis tool**, and its conclusions should never replace advice from a qualified healthcare professional.

## Modern GUI Upgrade

The latest version includes a dark modern dashboard designed for college demonstrations:

- Sidebar navigation
- Quick Demo / Example Cases
- Current fact chips
- Live fact counters
- Step-by-step reasoning timeline
- Color-coded inference states
- Knowledge-base rule table
- Dedicated inference log
- Inference completion status
- Complete Rule Base popup
- Educational medical disclaimer

The core `RuleEngine` and automated tests remain separate from the GUI.
