# Automated Web Application Deployment on AWS EC2

A basic DevOps project that containerises a simple web application with Docker and deploys it on an AWS EC2 Linux instance using Jenkins and Ansible.

## Tools used

- Linux
- AWS EC2
- Git and GitHub
- Jenkins
- Docker
- Ansible
- Shell scripting

## Architecture

```text
Developer push -> GitHub -> Jenkins pipeline -> Docker image build/test
               -> Ansible playbook -> AWS EC2 -> Docker container (port 80)
```

## Project structure

```text
.
├── app.py
├── Dockerfile
├── Jenkinsfile
└── ansible/
    ├── deploy.yml
    └── inventory.ini.example
```

## Deployment steps

1. Launch a Linux EC2 instance.
2. In the EC2 security group, allow SSH (port 22) from your IP and HTTP (port 80).
3. Copy `ansible/inventory.ini.example` to `ansible/inventory.ini` and replace the IP, user and key path with your own values. Never commit a `.pem` private key.
4. Test the Ansible connection:

   ```bash
   ansible -i ansible/inventory.ini ec2 -m ping
   ```

5. Run the deployment playbook:

   ```bash
   ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
   ```

6. Or run the Jenkins pipeline, which checks out the code, builds the Docker image, tests the container with `curl`, and then runs the Ansible deployment.

## Verification

```bash
curl http://YOUR_EC2_PUBLIC_IP
docker ps
docker logs sudeep-web-app
```

Open `http://YOUR_EC2_PUBLIC_IP` in a browser to see the application.

## Troubleshooting

- **Page does not load:** check the EC2 security group allows port 80, then run `docker ps` on the server.
- **Container exits:** run `docker logs sudeep-web-app` and read the error.
- **Ansible cannot connect:** check the IP, SSH user (`ec2-user` for Amazon Linux, `ubuntu` for Ubuntu), key path and key permissions (`chmod 400 your-key.pem`).
- **Port already in use:** run `sudo ss -tulpn | grep :80` to find the process using port 80.

## Rollback

Keep the previous image tag, then run the old version again:

```bash
docker rm -f sudeep-web-app
docker run -d --name sudeep-web-app --restart unless-stopped -p 80:80 sudeep-web-app:PREVIOUS_TAG
curl http://localhost
```

## What I learned

- Building and running Docker images and containers
- Writing a Jenkins declarative pipeline
- Configuring a Linux server repeatably with Ansible
- Verifying a deployment with `curl` and container logs
- Documenting deployment, troubleshooting and rollback steps
