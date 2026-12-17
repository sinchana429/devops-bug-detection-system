pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out project from GitHub'
                git branch: 'main',
                    url: 'https://github.com/sinchana429/devops-bug-detection-system.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:\\Users\\nsinc\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run Automated Tests') {
            steps {
                bat '"C:\\Users\\nsinc\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m pytest tests/ -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"C:\\Users\\nsinc\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t bug-detection-system:jenkins .'
            }
        }
    }
}
