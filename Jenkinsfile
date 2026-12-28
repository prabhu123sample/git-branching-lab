pipeline {
    agent any

    stages {
        stage('Welcome') {
            steps {
                echo 'Welcome to Jenkins CI/CD Pipeline'
            }
        }

        stage('Verify Source Code') {
            steps {
                bat 'echo Checking Banking Application'
                bat 'dir'
            }
        }
    }
}