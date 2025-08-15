from aws_cdk import (
    core,
    aws_iam as iam
)

class IamStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs) -> None:
        super().__init__(scope, id, **kwargs)
        # Create IAM Role
        role = iam.Role(
            self,
            "subhansuRole",
            assumed_by=iam.ServicePrincipal("ec2.amazonaws.com"),
            description="An example role assumed by EC2",
            managed_policies=[iam.ManagedPolicy.from_aws_managed_policy_name("AmazonS3ReadOnlyAccess")],
        )

        # Create IAM User
        user = iam.User(
            self,
            "subhansuUser",
            user_name="subhansuUser",
"
        )
        # Attach policy to user (optional, here using S3 read-only)
        user.add_managed_policy(iam.ManagedPolicy.from_aws_managed_policy_name("AmazonS3ReadOnlyAccess"))
