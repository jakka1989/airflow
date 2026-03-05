pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/yourrepo/airflow-project.git'
            }
        }

        stage('Install Python Dependencies') {
            steps {
                sh '''
                pip install psycopg2-binary
                '''
            }
        }

        stage('Trigger Airflow DAG') {
            steps {
                sh '''
                airflow dags trigger insert_db_data
                '''
            }
        }

    }
}
