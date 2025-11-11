from fastapi import FastAPI

app = FastAPI(title="Simple API")

@app.get("/api/subject")
def get_subject():
    return {
        "title": "캡스톤 프로젝트 주제",
        "summary": "방 시스템을 이용한 통화 프로그램",
        "goal": "사용자들이 보다 쉽게 이어지는 공간 형성"
    }

@app.get("/api/rationale")
def get_rationale():
    return {
        "problem": "기존 통화 방식은 초대를 통해 이루어지기에 불현함 형성",
        "necessity": "사용자 들의 만남이 가벼워짐",
        "value": "목표가 같은 사용자들이 쉽고 빠르게 만날 수 있음"
    }

@app.get("/api/features")
def get_features():
    return {
        "feature1": "방 추가",
        "feature2": "친구 추가",
        "feature3": "통화 기능"
    }

@app.get("/api/environment")
def get_environment():
    return {
        "language": "Python",
        "framework": "FastAPI",
        "deployment": "Docker, Nginx, AWS EC2/ECS",
        "version_control": "Git, GitHub"
    }

@app.get("/api/team")
def get_team():
    return {
        "member1": {"name": "류영현", "role": "백엔드 개발", "function": "친구 기능 및 db연동"},
        "member2": {"name": "정종하", "role": "백엔드 개발", "function": "통화 및 로그인 기능"},
        "member3": {"name": "김병수", "role": "프론트엔드 개발", "function": "UI/UX 구현"}
    }

