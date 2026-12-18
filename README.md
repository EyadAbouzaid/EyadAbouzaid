# Eyad Abouzaid

**Cloud & DevOps** · Telecommunication Engineering student at HTI, Egypt

I build AWS infrastructure with Terraform and run containerized workloads on Kubernetes. I hold the AWS Certified Cloud Practitioner and I'm working toward the Solutions Architect Associate.

`Terraform` `AWS (VPC, EKS, ECR, IAM/IRSA, EBS)` `Docker` `Kubernetes` `Jenkins` `Ansible` `Linux`

## PayOps, team final project (DEPI)

A payments platform built by a team of five. My lane was cloud and IaC: the VPC, the EKS cluster, the ECR registries, the IAM roles, and the Terraform that provisions them, plus the encrypted gp3 default StorageClass the four app PVCs need.

No NAT gateway by design: nodes run in public subnets to keep the monthly cost down, and the trade-off is public node IPs with no private-subnet boundary. GitOps with Argo CD, monitoring, and the application services were teammates' lanes.

- [The Terraform behind it](https://github.com/EyadAbouzaid/PayOps---Q1/tree/main/terraform)
- [Build notes: the decisions, the costs, and what I'd change](https://github.com/EyadAbouzaid/PayOps---Q1/blob/main/terraform/docs/cloud-iac-notes.pdf)

## Elsewhere

- LinkedIn: [in/eyad-abouzaid](https://www.linkedin.com/in/eyad-abouzaid/)
- Email: eyadabouzaid.tq@gmail.com
