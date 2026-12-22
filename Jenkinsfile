pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Build') {
            steps { bat 'python -m py_compile app.py' }
        }

        stage('Test') {
            steps { bat 'python -m unittest app' }
        }

        stage('Run Application') {
            steps { bat 'python app.py' }
        }
    }

    post {
        success { echo 'CI Pipeline SUCCESS' }
        failure { echo 'CI Pipeline FAILED' }
    }
}
