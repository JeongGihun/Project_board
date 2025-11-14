def format_datetime(value, fmt='%Y년 %m월 %d일 %p %I:%M'):
    return value.strftime(fmt)

# 다른 파일에 정의해도 상관 없지만, 유지보수성을 위해 따로 파일을 생성
# 기본적으로 python 내장함수와 비슷하나, 깔끔한 처리를 위해 새로 작성