import pulumi
from hosts.bastion.security_group import create_bastion_sg
from hosts.bastion.instance import create_bastion_instance
from hosts.db.security_group import create_db_sg
from hosts.db.rds_instance import create_db_subnet_group, create_rds_instance
from hosts.webApp.security_group import create_web_sg
from hosts.webApp.instance import create_web_server
from config import network_resources

def initialize():
    # === Bastion Host ===
    bastion_sg = create_bastion_sg(network_resources["vpc"])
    bastion = create_bastion_instance(
        network_resources["public_subnets"][0], 
        bastion_sg
    )
    network_resources["bastion"] = bastion

    # === DataBase (RDS) ===
    db_sg = create_db_sg(network_resources["vpc"])
    db_subnet_group = create_db_subnet_group()
    rds_instance = create_rds_instance(db_subnet_group, db_sg)
    network_resources["db_instance"] = rds_instance

    # === WebApp Server ===
    web_sg = create_web_sg(network_resources["vpc"])
    web_instance = create_web_server(
        network_resources["private_subnets"][0], 
        web_sg
    )
    network_resources["web_sg"] = web_sg
    network_resources["web_instance"] = web_instance

    # === Outputs ===
    pulumi.export("bastion_public_ip", bastion.public_ip)
    pulumi.export("rds_endpoint", rds_instance.endpoint)
    pulumi.export("web_private_ip", web_instance.private_ip)
