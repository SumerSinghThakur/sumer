"""Core rule-based inference engine for the Rule-Based Expert System."""

from dataclasses import dataclass
from typing import Iterable, List, Set, Tuple


@dataclass(frozen=True)
class Rule:
    """A rule with one or more conditions and exactly one conclusion."""
    conditions: Tuple[str, ...]
    conclusion: str

    def __post_init__(self):
        cleaned = tuple(c.strip().lower() for c in self.conditions if c and c.strip())
        conclusion = self.conclusion.strip().lower() if self.conclusion else ""

        if not cleaned:
            raise ValueError("A rule must contain at least one condition.")
        if not conclusion:
            raise ValueError("A rule must contain a conclusion.")

        object.__setattr__(self, "conditions", cleaned)
        object.__setattr__(self, "conclusion", conclusion)

    def is_triggered(self, facts: Set[str]) -> bool:
        return all(condition in facts for condition in self.conditions)

    def text(self) -> str:
        return f"{' AND '.join(self.conditions)} -> {self.conclusion}"


class RuleEngine:
    """Forward-chaining inference engine."""

    def __init__(self, rules: Iterable[Rule]):
        self.rules = list(rules)
        self._validate_rules()

    def _validate_rules(self) -> None:
        for rule in self.rules:
            if not isinstance(rule, Rule):
                raise TypeError("All rules must be Rule objects.")

    def infer(self, initial_facts: Iterable[str]):
        """
        Run forward chaining until no new fact can be inferred.

        Returns:
            facts: final set of facts
            fired_rules: ordered list of (rule, step_number)
            inferred_facts: facts added by the engine, in inference order
        """
        facts = {
            str(fact).strip().lower()
            for fact in initial_facts
            if str(fact).strip()
        }

        fired_rules: List[Tuple[Rule, int]] = []
        inferred_facts: List[str] = []
        fired_rule_indexes = set()
        step = 0

        while True:
            new_fact_added = False

            for index, rule in enumerate(self.rules):
                if index in fired_rule_indexes:
                    continue

                if rule.is_triggered(facts):
                    fired_rule_indexes.add(index)
                    step += 1
                    fired_rules.append((rule, step))

                    if rule.conclusion not in facts:
                        facts.add(rule.conclusion)
                        inferred_facts.append(rule.conclusion)
                        new_fact_added = True

            if not new_fact_added:
                break

        return facts, fired_rules, inferred_facts
