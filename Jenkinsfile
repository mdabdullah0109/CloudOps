pipeline {

    agent any

    stages {

        stage('Welcome') {
            steps {
                echo 'Welcome to CloudOps CI/CD!'
            }
        }

        stage('Checkout Information') {
            steps {
                echo 'Preparing CloudOps source code'
            }
        }

        stage('Check Environment') {
            steps {
                sh 'whoami'
                sh 'docker --version'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t cloudops-app:1.2 .'
            }
        }

        stage('Health Check') {
            steps {
                sh 'curl -f http://localhost:5000/health'
            }
        }
    }
}
