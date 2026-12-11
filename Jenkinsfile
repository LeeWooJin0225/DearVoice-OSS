pipeline {
    agent any

    parameters {
        // 배포는 클러스터가 연결된 경우에만 체크해서 돌림
        booleanParam(name: 'DEPLOY', defaultValue: false, description: 'k8s에 배포까지 할지')
    }

    environment {
        DOCKERHUB_ID = 'wjlee'
        TAG = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t $DOCKERHUB_ID/dv-backend:$TAG backend'
                sh 'docker build -t $DOCKERHUB_ID/dv-frontend:$TAG frontend/dearvoice'
            }
        }

        stage('Test') {
            steps {
                // 방금 만든 이미지 안에서 테스트 -> 실제로 배포될 이미지 그대로 검사하는 것
                // DB는 settings_test에서 SQLite로 바꿔서 MySQL 없이도 돌아감
                sh 'docker run --rm $DOCKERHUB_ID/dv-backend:$TAG python manage.py test --settings=config.settings_test'
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh 'echo $PASS | docker login -u $USER --password-stdin'
                }
                sh 'docker push $DOCKERHUB_ID/dv-backend:$TAG'
                sh 'docker push $DOCKERHUB_ID/dv-frontend:$TAG'
            }
        }

        stage('Deploy') {
            when { expression { params.DEPLOY } }
            steps {
                // 매니페스트는 이미 apply 되어 있다고 보고, 이미지 태그만 새 걸로 바꿈
                sh 'kubectl -n dearvoice-solo set image deployment/backend backend=$DOCKERHUB_ID/dv-backend:$TAG'
                sh 'kubectl -n dearvoice-solo set image deployment/celery celery=$DOCKERHUB_ID/dv-backend:$TAG'
                sh 'kubectl -n dearvoice-solo set image deployment/frontend frontend=$DOCKERHUB_ID/dv-frontend:$TAG'
                sh 'kubectl -n dearvoice-solo rollout status deployment/backend --timeout=180s'
            }
        }
    }

    post {
        always {
            // VM 디스크 안 차게 안 쓰는 이미지 정리
            sh 'docker image prune -f'
        }
    }
}
