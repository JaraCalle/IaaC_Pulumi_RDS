import pulumi_aws as aws
from config import app_private_cidrs

def create_db_sg(vpc: aws.ec2.Vpc) -> aws.ec2.SecurityGroup:
    db_sg = aws.ec2.SecurityGroup(
        "sgDB-CMS",
        vpc_id=vpc.id,
        description="Allows SQL Access from private subnets and SSH from bastion",
        ingress=[
            # Acces MySQL from the private subnets of the WebApps
            aws.ec2.SecurityGroupIngressArgs(
                protocol="tcp",
                from_port=3306,
                to_port=3306,
                cidr_blocks=app_private_cidrs
            ),
            # Acces SSH from the public subnet of the Bastion
            aws.ec2.SecurityGroupIngressArgs(
                protocol="tcp",
                from_port=22,
                to_port=22,
                cidr_blocks=["172.16.1.0/24"]
            )
        ],
        egress=[
            aws.ec2.SecurityGroupEgressArgs(
                protocol="-1",
                from_port=0,
                to_port=0,
                cidr_blocks=["0.0.0.0/0"],
            )
        ],
        tags={"Name": "sgDB-CMS"}
    )

    return db_sg
