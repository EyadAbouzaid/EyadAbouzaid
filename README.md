# Eyad Abouzaid

**Cloud & DevOps** · Telecommunication Engineering student at HTI, Egypt

I build AWS infrastructure with Terraform and run containerized workloads on Kubernetes. I hold the AWS Certified Cloud Practitioner and I'm working toward the Solutions Architect Associate.

## What I work on

- Infrastructure: AWS through Terraform: VPC, EKS, ECR, IAM roles and IRSA
- Containers: Kubernetes Deployments, Services, probes and PVCs, with Docker images
- Delivery: GitHub Actions and Jenkins pipelines, checks running on every push

## PayOps, team final project (DEPI)

A payments platform built by a team of five. My lane was cloud and IaC: the VPC, the EKS cluster, the ECR registries, the IAM roles, and the Terraform that provisions them, plus the encrypted gp3 default StorageClass the four app PVCs need.

No NAT gateway by design: nodes run in public subnets to keep the monthly cost down, and the trade-off is public node IPs with no private-subnet boundary. GitOps with Argo CD, monitoring, and the application services were teammates' lanes.

- [The Terraform behind it](https://github.com/EyadAbouzaid/PayOps---Q1/tree/main/terraform)
- [Build notes: the decisions, the costs, and what I'd change](https://github.com/EyadAbouzaid/PayOps---Q1/blob/main/terraform/docs/cloud-iac-notes.pdf)

## Deploy lab

One small Python service, deployed two ways: to a kind cluster, and to an EC2 instance that Terraform provisions entirely through `user_data`. CI validates both halves offline, so the repo can be checked without a cloud account.

- [k8s-ec2-deploy-lab](https://github.com/EyadAbouzaid/k8s-ec2-deploy-lab)

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="github-metrics-dark.svg?v=2">
  <img alt="Contributions in the last year, updated daily" src="github-metrics-light.svg?v=2">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="devops-toolbox-dark.svg?v=2">
  <img alt="DevOps toolbox: Terraform, AWS VPC EKS ECR and IAM, Kubernetes, Docker, Jenkins, Ansible, GitHub Actions, Linux, Bash and Python" src="devops-toolbox-light.svg?v=2">
</picture>

## Elsewhere

- Portfolio: [eyadabouzaid.github.io/portfolio](https://eyadabouzaid.github.io/portfolio/)
- LinkedIn: [in/eyad-abouzaid](https://www.linkedin.com/in/eyad-abouzaid/)
- Email: eyadabouzaid.tq@gmail.com

Open to a DevOps or cloud internship.
