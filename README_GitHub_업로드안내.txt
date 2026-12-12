기흥레스피아 수선유지비 예산 집행현황 - 홈 화면 아이콘 수정본

[중요] ZIP 안의 파일과 폴더를 GitHub 저장소 budget의 최상위(root)에 그대로 업로드하세요.
index.html은 기존 파일을 교체하고, manifest.webmanifest와 icons 폴더는 추가/교체합니다.

최종 구조:
index.html
manifest.webmanifest
icons/apple-touch-icon.png
icons/favicon-32.png
icons/icon-192.png
icons/icon-512.png

GitHub 저장소 주소: https://github.com/yash3928/budget
웹사이트 주소: https://yash3928.github.io/budget/

이 수정본은 /budget/ 경로를 명시적으로 사용합니다. 기존 예산관리 로직 및 Firebase 코드는 변경하지 않았으며,
index.html의 head 안 아이콘/PWA 메타태그와 manifest의 경로 설정만 수정했습니다.
