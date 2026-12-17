pipeline {
    agent any

    environment {
        IMAGE_NAME = 'sudeep-web-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
                sh 'docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest'
            }
        }

        stage('Test Container') {
            steps {
                sh '''
                    docker rm -f sudeep-web-app-test || true
                    docker run -d --name sudeep-web-app-test -p 8081:80 ${IMAGE_NAME}:${IMAGE_TAG}
                    sleep 3
                    curl -f http://localhost:8081
                    docker logs sudeep-web-app-test
                    docker rm -f sudeep-web-app-test
                '''
            }
        }

        stage('Deploy with Ansible') {
            steps {
                sh 'ansible-playbook -i ansible/inventory.ini ansible/deploy.yml'
            }
        }
    }

    post {
        always {
            sh 'docker images | head'
        }
        failure {
            echo 'Pipeline failed. Check the stage logs above.'
        }
    }
}
