"""Knowledge base for the demonstration health/symptom expert system."""

from rule_engine import Rule


FACTS = [
    "fever",
    "cough",
    "sore_throat",
    "body_pain",
    "headache",
    "fatigue",
]

RULES = [
    Rule(("fever", "cough"), "possible_flu"),
    Rule(("possible_flu", "sore_throat"), "flu"),
    Rule(("flu",), "recommend_rest"),
    Rule(("flu", "body_pain"), "recommend_doctor"),
    Rule(("fever", "body_pain"), "possible_infection"),
    Rule(("possible_infection", "fatigue"), "needs_evaluation"),
    Rule(("cough", "sore_throat"), "possible_throat_irritation"),
    Rule(("headache", "fatigue"), "possible_tiredness"),
    Rule(("possible_tiredness", "fever"), "monitor_symptoms"),
    Rule(("recommend_doctor",), "seek_medical_advice"),
]
