#!/usr/bin/env python3
from aws_cdk import core
from iam_stack.iam_stack import IamStack

app = core.App()
IamStack(app, "IamStack")
app.synth()
