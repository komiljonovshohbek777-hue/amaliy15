// Jenkinsfile
pipeline {
    agent any
    stages {
        stage('Ornatish') {
            steps { sh 'pip install -r requirements.txt' }
        }
        stage('Test') {
            steps { sh 'pytest -q --junitxml=hisobot.xml' }
        }
        stage('Tugash') {
            steps { echo "Testlar tugadi" }
        }
    }
    post {
        always { junit 'hisobot.xml' }
    }
}
