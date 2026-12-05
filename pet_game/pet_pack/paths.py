# paths 모듈 역할: 이미지, 저장, 기타 모듈 파일의 위치 관리

import os #windows기능을 쓸 수 있게 해주는 모듈




# 예시 프로젝트 위치: C:/pet_game
# 코드 파일 위치: C:/pet_game/pet_pack/paths.py
# 이미지 위치: C:/pet_game/images/pet.png


# __file__: 이 코드가 작성된 파일(paths.py)의 경로
# abspath(): 경로를 전체 위치가 포함된 절대 경로로 변환
# 결과 예시: C:/pet_game/pet_pack/paths.py
MODULE_FILE = os.path.abspath(__file__)



# dirname(): 상위 폴더 경로
# pet_pack 폴더
# 결과 예시: C:/pet_game/pet_pack
PACKAGE_DIR = os.path.dirname(MODULE_FILE)

# dirname()을 한 번 더 사용해 상위 폴더로 이동
# 프로그램 전체가 들어 있는 프로젝트 폴더
# 결과 예시: C:/pet_game

#직접작성해보세요
# BASE_DIR = @@@@@@@






BASE_DIR = os.path.dirname(PACKAGE_DIR)

#join() 문자열 합치기 함수를 사용해 이미지 경로 저장
# 프로젝트 폴더 + images 폴더 + pet.png 파일
# 이미지 파일의 전체 경로
IMAGE_PATH = os.path.join(BASE_DIR, "images", "pet.png")




#일단 여기까지작성 후 stroage할때 돌아와서 마저 작성



# 프로젝트 폴더 + save.json 파일
# 저장 파일의 전체 경로
SAVE_PATH = os.path.join(BASE_DIR, "save.json")

