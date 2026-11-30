from src.main import parse_specifications, design_test_cases, convert_to_gherkin, demo

def test_parse_specifications():
    specs = {
        'items': [
            {'id': '1', 'description': 'should display the main menu'},
            {'id': '2', 'description': 'should play music'},
            {'id': '3', 'description': 'should navigate to settings'}
        ]
    }
    expected = {'1': 'should display the main menu', '2': 'should play music', '3': 'should navigate to settings'}
    assert parse_specifications(specs) == expected

def test_design_test_cases():
    specs = {'1': 'should display the main menu', '2': 'should play music', '3': 'should navigate to settings'}
    expected = [{'id': '1', 'description': 'Test 1'}, {'id': '2', 'description': 'Test 2'}, {'id': '3', 'description': 'Test 3'}]
    assert design_test_cases(specs) == expected

def test_convert_to_gherkin():
    test_cases = [{'id': '1', 'description': 'Test 1'}, {'id': '2', 'description': 'Test 2'}, {'id': '3', 'description': 'Test 3'}]
    expected = [
        {'id': '1', 'scenario': 'Scenario: 1\n  Given the system is running\n  When the user Test 1\n  Then the system should respond correctly'},
        {'id': '2', 'scenario': 'Scenario: 2\n  Given the system is running\n  When the user Test 2\n  Then the system should respond correctly'},
        {'id': '3', 'scenario': 'Scenario: 3\n  Given the system is running\n  When the user Test 3\n  Then the system should respond correctly'}
    ]
    assert convert_to_gherkin(test_cases) == expected

def test_demo():
    result = demo()
    expected_parsed_specs = {'1': 'should display the main menu', '2': 'should play music', '3': 'should navigate to settings'}
    expected_test_cases = [{'description': 'Test 1', 'id': '1'}, {'description': 'Test 2', 'id': '2'}, {'description': 'Test 3', 'id': '3'}]
    expected_gherkin_scenarios = [
        {'id': '1', 'scenario': 'Scenario: 1\n  Given the system is running\n  When the user Test 1\n  Then the system should respond correctly'},
        {'id': '2', 'scenario': 'Scenario: 2\n  Given the system is running\n  When the user Test 2\n  Then the system should respond correctly'},
        {'id': '3', 'scenario': 'Scenario: 3\n  Given the system is running\n  When the user Test 3\n  Then the system should respond correctly'}
    ]
    assert result['parsed_specs'] == expected_parsed_specs
    assert result['test_cases'] == expected_test_cases
    assert result['gherkin_scenarios'] == expected_gherkin_scenarios
