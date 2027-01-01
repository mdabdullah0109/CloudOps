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

        stage('Test Docker Image') {
            steps {
                sh '''
                    CONTAINER_NAME=cloudops-test-${BUILD_NUMBER}

                    docker run -d \
                        --name "$CONTAINER_NAME" \
                        -p 18081:5000 \
                        cloudops-app:1.2

                    trap 'docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true' EXIT

                    for i in $(seq 1 10); do
                        if curl -fsS http://localhost:18081/health; then
                            echo "Docker image health check passed!"
                            exit 0
                        fi

                        echo "Waiting for application to start..."
                        sleep 2
                    done

                    echo "Health check failed!"
                    docker logs "$CONTAINER_NAME"
                    exit 1
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker compose up -d'
            }
        }

    }
}
