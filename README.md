# 캡스톤 프로젝트 소개 웹 (EC2 + Docker, 또는 로컬)
본 저장소는 캡스톤 프로젝트 단일 소개 페이지와 API를 제공합니다.

## 1. 작품주제 (Subject)
- 제목: 캡스톤 프로젝트 주제
- 요약: 방 시스템을 이용한 통화 프로그램
- 목표: 사용자들이 보다 쉽게 이어지는 공간 형성

## 2. 실용적 근거 (Rationale)
- 문제: 기존 통화 방식은 초대를 통해 이루어지기에 불현함 형성
- 필요성: 사용자 들의 만남이 가벼워짐
- 가치: 목표가 같은 사용자들이 쉽고 빠르게 만날 수 있음

## 3. 핵심기능 (Features)
- 기능 1: 방 추가
- 기능 2: 친구 추가
- 기능 3: 통화 기능

## 4. 구현환경 (Environment)
- 개발 언어: Python
- 프레임워크: FastAPI
- 배포 환경: Docker, Nginx, AWS EC2/ECS
- 버전 관리: Git, GitHub

## 5. 팀원 구성 및 역할 (Team)
- 류영현 - 백엔드 개발 (친구 기능 및 db연동)
- 정종하 - 백엔드 개발 (통화 및 로그인 기능)
- 김병수 - 프론트엔드 개발 (UI/UX 구현)

## 6. 실행 방법 (Run)
1.  프로젝트 디렉터리로 이동합니다.
    ```bash
    cd C:(프로젝트 저장 공간)\simple-api-nginx
    ```
2.  Docker Compose를 사용하여 컨테이너를 빌드하고 실행합니다.
    ```bash
    docker compose up --build -d
    ```
3.  웹 브라우저에서 다음 주소로 접속하여 애플리케이션을 확인합니다.
    -   웹 페이지: `http://localhost:8080/`
    -   API 예시: `http://localhost:8080/api/subject`
    -   (EC2 배포 시에는 `localhost` 대신 EC2 인스턴스의 Public IP 주소를 사용합니다.)