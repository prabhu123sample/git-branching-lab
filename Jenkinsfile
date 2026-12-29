pipeline {
    agent any

    stages {

        stage('Welcome') {
            steps {
                echo 'Welcome to Jenkins CI/CD Pipeline'
                echo 'Starting Python Banking Application CI'
            }
        }
        stage('Check Python 3.12') {
            steps {
                 bat '"C:\\Users\\Prabhu\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" --version'
            }
        }

        stage('Verify Source Code') {
            steps {
                bat 'echo Checking Banking Application'
                bat 'dir'
            }
        }

        stage('Check Python Environment') {
            steps {
                echo 'Checking Python installation on Jenkins agent'

                bat 'whoami'
                bat 'where python'
                bat 'python --version'
                bat 'python -m pip --version'
            }
        }
    }

    post {
        success {
            echo 'Jenkins pipeline completed successfully!'
        }

        failure {
            echo 'Jenkins pipeline failed. Check Console Output.'
        }

        always {
            echo 'Jenkins pipeline execution finished.'
        }
    }
}