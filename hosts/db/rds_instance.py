import pulumi
import pulumi_aws as aws
from config import network_resources

def create_db_subnet_group() -> aws.rds.SubnetGroup:
    return aws.rds.SubnetGroup(
        "db-subnet-group",
        description="Subnet group for RDS",
        subnet_ids=network_resources["private_subnets"][2:],
        tags={"Name": "db-subnet-group"}
    )

def create_rds_instance(subnet_group: aws.rds.SubnetGroup, db_sg: aws.ec2.SecurityGroup) -> aws.rds.Instance:
    db_instance = aws.rds.Instance(
    "rds-mariadb",
    aws.rds.InstanceArgs(
        allocated_storage=20,
        engine="mariadb",
        engine_version="10.11.14",
        instance_class="db.t3.micro",
        db_subnet_group_name=subnet_group.name,
        vpc_security_group_ids=[db_sg.id],
        multi_az=True,
        publicly_accessible=False,
        username="wpuser",
        password="wppassword",
        skip_final_snapshot=True,
        tags={"Name": "drupal-db"},
    )
)


    pulumi.export("rds_endpoint", db_instance.endpoint)
    return db_instance
