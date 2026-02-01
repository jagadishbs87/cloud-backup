pipeline {
  agent any
  stages {
    stage('Clone') {
      steps {
        git 'https://github.com/your-username/cloud-backup'
      }
    }
    stage('Build Docker') {
      steps {
        sh 'docker build -t cloud-backup .'
      }
    }
    stage('Run Backup') {
      steps {
        sh 'docker run cloud-backup'
      }
    }
  }
}
