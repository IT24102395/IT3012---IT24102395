# Lab 05 - Step 1.1: Building the Knowledge Base (KB)
from typing import List, Set, Tuple


class KnowledgeBase:
    """Declarative Knowledge Base for storing Facts (current percepts) and Rules (Horn Clauses)."""

    def __init__(self):
        # Store unique string facts (e.g., "TargetVisible")
        self.facts: Set[str] = set()
        # Store rules as tuples: ([list_of_premises], "conclusion_string")
        self.rules: List[Tuple[List[str], str]] = []

    def tell_fact(self, fact_string: str) -> None:
        """Add a fact string to the knowledge base."""
        self.facts.add(fact_string)

    def tell_rule(self, premise_list: List[str], conclusion_string: str) -> None:
        """Append a Horn clause rule as a tuple of (premise_list, conclusion_string)."""
        self.rules.append((premise_list, conclusion_string))

    def clear_facts(self) -> None:
        """Empty the facts set."""
        self.facts.clear()

    # Lab 05: Part 2: Implementing Forward Chaining
    def forward_chain(self) -> None:
        """Deduce new facts from current facts and rules using forward chaining."""
        new_facts_added = True

        while new_facts_added:
            new_facts_added = False

            for premises, conclusion in self.rules:
                if conclusion not in self.facts:
                    # Modus Ponens Check
                    if all(premise in self.facts for premise in premises):
                        self.facts.add(conclusion)
                        new_facts_added = True
