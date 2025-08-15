#!/usr/bin/env python3
from aws_cdk import (
    Stack,
    aws_iam as iam,
    CfnOutput,
    Duration,
    App
)
from constructs import Construct

class IamStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Create an IAM group
        developers = iam.Group(
            self, 'DevelopersGroup',
            group_name='Developers',
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name('ReadOnlyAccess')
            ]
        )

        # Create an IAM role that can be assumed by developers
        developer_role = iam.Role(
            self, 'DeveloperRole',
            assumed_by=iam.AccountRootPrincipal(),
            description='Role for developers with elevated permissions',
            max_session_duration=Duration.hours(8)
        )

        # Add policies to the role
        developer_role.add_managed_policy(
            iam.ManagedPolicy.from_aws_managed_policy_name('AWSLambda_FullAccess')
        )

        # Create a custom policy
        custom_policy = iam.ManagedPolicy(
            self, 'CustomDeveloperPolicy',
            statements=[
                iam.PolicyStatement(
                    effect=iam.Effect.ALLOW,
                    actions=[
                        's3:GetObject',
                        's3:PutObject',
                        's3:ListBucket'
                    ],
                    resources=[
                        'arn:aws:s3:::your-bucket-name/*',
                        'arn:aws:s3:::your-bucket-name'
                    ]
                )
            ]
        )

        # Attach the custom policy to the group
        developers.add_managed_policy(custom_policy)

        # Create an IAM user
        user = iam.User(
            self, 'DevUser',
            user_name='developer1',
            groups=[developers]
        )

        # Output the role ARN
        CfnOutput(
            self, 'DeveloperRoleArn',
            value=developer_role.role_arn,
            description='ARN of the developer role',
            export_name='DeveloperRoleArn'
        )

app = App()
IamStack(app, "IamStack")
app.synth()
