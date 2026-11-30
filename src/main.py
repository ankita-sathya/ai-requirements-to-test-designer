import json

def parse_specifications(specs: dict) -> dict:
    """Parse infotainment functional specifications."""
    return {item['id']: item['description'] for item in specs['items']}

def design_test_cases(specs: dict) -> list:
    """Design ISTQB-compliant test cases."""
    return [{'id': spec_id, 'description': f"Test {spec_id}"} for spec_id in specs]

def convert_to_gherkin(test_cases: list) -> list:
    """Convert test cases to Gherkin scenarios."""
    return [{'id': tc['id'], 'scenario': f"Scenario: {tc['id']}\n  Given the system is running\n  When the user {tc['description']}\n  Then the system should respond correctly"} for tc in test_cases]

def demo() -> dict:
    """Run the functions on sample data."""
    specs = {
        'items': [
            {'id': '1', 'description': 'should display the main menu'},
            {'id': '2', 'description': 'should play music'},
            {'id': '3', 'description': 'should navigate to settings'}
        ]
    }
    parsed_specs = parse_specifications(specs)
    test_cases = design_test_cases(parsed_specs)
    gherkin_scenarios = convert_to_gherkin(test_cases)
    return {'parsed_specs': parsed_specs, 'test_cases': test_cases, 'gherkin_scenarios': gherkin_scenarios}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
