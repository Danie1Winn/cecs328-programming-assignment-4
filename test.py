from cecs328pa4 import *

def tests():
    print("Building an Ocean Tree...")
    # exact tree from professor's examples
    area = OceanNode({"mako shark", "blue whale"},
        OceanNode({"krill", "angelfish", "zebra fish"}, 
            None,
            OceanNode({"squid", "sand shark"}, 
                OceanNode({"eel", "manta ray", "lemon shark"}, None, None), 
                None
            )
        ),
        OceanNode({"squid", "lemon shark"}, None, None)
    )

    # search_set, expected_output
    test_cases = [
    ({"mako shark"}, (True, 0)),
        ({"mako shark", "polar bear"}, (False, 0)),
        ({"mako shark", "squid"}, (False, 0)),
        ({"manta ray"}, (True, 3)),
        ({"squid", "lemon shark"}, (True, 1)),
        ({"squid"}, (True, 1)) 
    ]

    print("Testing...")
    passed = 0
    for i, (search_animals, expected) in enumerate(test_cases, 1):
        result = ocean_explore(area, search_animals)

        if result == expected:
            print(f"Test {i} Passed | Search {search_animals} -> Result: {result}")
            passed += 1
        else:
            print(f"Test {i} Failed | Search: {search_animals}")
            print(f"Expected: {expected}, but result was: {result}")

    print("\nSummary:")
    print(f"{passed}/{len(test_cases)} Tests Passed")
    if passed == len(test_cases):
        print("All code matches professor's examples")

if __name__ == "__main__":
    tests()