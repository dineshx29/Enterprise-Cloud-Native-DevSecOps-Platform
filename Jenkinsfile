pipeline {
  agent any

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Frontend Build') {
      steps {
        dir('frontend') {
          sh 'npm ci'
          sh 'npm run build'
        }
      }
    }

    stage('Security Scan') {
      steps {
        sh 'trivy fs --severity HIGH,CRITICAL . || true'
        sh 'bandit -r services || true'
      }
    }

    stage('Docker Build') {
      steps {
        sh 'docker compose build'
      }
    }
  }
}
