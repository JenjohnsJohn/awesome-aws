def candidate(history):
    return next((key for key, marker in history if not marker), None)


if __name__ == "__main__":
    assert candidate([("v3",True),("v2",False),("v1",False)]) == "v2"
    assert candidate([("v1",True)]) is None
    assert candidate([]) is None
    print("All examples passed")
