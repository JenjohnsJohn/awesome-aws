# Awesome AWS storage

Rehearse an S3 version recovery decision on a synthetic history.

## Decision

Compare an object whose newest entry is a delete marker with a key that has no surviving content versions. Choose a surviving version for a recovery copy and validate it before changing the current object. Review lifecycle expiration separately. This example contacts no AWS account.

## Reading path

1. [Understand version history](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
2. [Interpret delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html)
3. [Review expiration rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def candidate(history):
    return next((key for key, marker in history if not marker), None)

assert candidate([("v3",True),("v2",False),("v1",False)]) == "v2"
assert candidate([("v1",True)]) is None
assert candidate([]) is None
```

## Limitations

Assumes a newest-first history with version IDs and marker flags. Permissions, storage class and retention locks can change recovery options. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
