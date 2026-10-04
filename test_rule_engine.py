"""Automated tests for the forward-chaining rule engine."""

import unittest

from rule_engine import Rule, RuleEngine


class TestRuleEngine(unittest.TestCase):
    def test_single_step_inference(self):
        engine = RuleEngine([Rule(("fever", "cough"), "possible_flu")])
        facts, fired, inferred = engine.infer({"fever", "cough"})
        self.assertIn("possible_flu", facts)
        self.assertEqual(inferred, ["possible_flu"])
        self.assertEqual(len(fired), 1)

    def test_multi_step_inference(self):
        rules = [
            Rule(("fever", "cough"), "possible_flu"),
            Rule(("possible_flu", "sore_throat"), "flu"),
            Rule(("flu",), "recommend_rest"),
        ]
        engine = RuleEngine(rules)
        facts, fired, inferred = engine.infer({"fever", "cough", "sore_throat"})
        self.assertEqual(
            inferred,
            ["possible_flu", "flu", "recommend_rest"],
        )
        self.assertEqual(len(fired), 3)

    def test_multiple_conclusions(self):
        rules = [
            Rule(("flu",), "recommend_rest"),
            Rule(("flu",), "recommend_doctor"),
        ]
        engine = RuleEngine(rules)
        _, _, inferred = engine.infer({"flu"})
        self.assertEqual(
            set(inferred),
            {"recommend_rest", "recommend_doctor"},
        )

    def test_no_matching_rules(self):
        engine = RuleEngine([Rule(("fever", "cough"), "flu")])
        facts, fired, inferred = engine.infer({"headache"})
        self.assertEqual(facts, {"headache"})
        self.assertEqual(fired, [])
        self.assertEqual(inferred, [])

    def test_duplicate_facts(self):
        engine = RuleEngine([Rule(("fever",), "possible_fever")])
        facts, _, inferred = engine.infer(["fever", "fever", "fever"])
        self.assertEqual(facts, {"fever", "possible_fever"})
        self.assertEqual(inferred, ["possible_fever"])

    def test_chaining_until_stable(self):
        rules = [
            Rule(("a",), "b"),
            Rule(("b",), "c"),
            Rule(("c",), "d"),
            Rule(("d",), "e"),
        ]
        engine = RuleEngine(rules)
        _, fired, inferred = engine.infer({"a"})
        self.assertEqual(inferred, ["b", "c", "d", "e"])
        self.assertEqual(len(fired), 4)

    def test_rule_fires_only_once(self):
        # A rule whose conclusion is already present must not fire repeatedly.
        engine = RuleEngine([Rule(("a",), "a")])
        facts, fired, inferred = engine.infer({"a"})
        self.assertEqual(facts, {"a"})
        self.assertEqual(len(fired), 1)
        self.assertEqual(inferred, [])

    def test_invalid_rule(self):
        with self.assertRaises(ValueError):
            Rule((), "conclusion")
        with self.assertRaises(ValueError):
            Rule(("condition",), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
