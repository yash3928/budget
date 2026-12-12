# PLC AI Studio (GitHub Pages)

정적 웹사이트 미리보기 패키지입니다.

## GitHub Pages 배포
1. GitHub에서 새 저장소 `plc-ai-studio`를 만듭니다.
2. 저장소에 이 폴더 안의 파일을 업로드합니다. (`index.html`, `.nojekyll`, `README.md`)
3. 저장소의 **Settings → Pages**로 이동합니다.
4. **Build and deployment → Deploy from a branch**를 선택합니다.
5. Branch는 `main`, folder는 `/ (root)`로 선택하고 Save를 누릅니다.
6. 배포 완료 후 표시되는 `https://<GitHub사용자명>.github.io/plc-ai-studio/` 주소로 접속합니다.

## 현재 GitHub Pages 버전에서 되는 기능
- 반응형 대시보드 및 메뉴 이동
- 프로젝트 이름과 파일 이름을 이용한 화면 흐름 확인
- 분석 요청/수정 요청 미리보기
- 검증 체크리스트 및 화면 확인

## 중요한 제한
GitHub Pages는 정적 호스팅이므로 Python 서버를 실행하지 않습니다. 이 버전은 PLC 파일을 서버에 업로드하거나 안전하게 보관하지 않으며, 실제 AI 래더 분석·수정·XG5000 프로젝트 재생성도 하지 않습니다. 실제 파일 저장과 AI 분석을 구현할 때는 별도 백엔드 서버와 인증·권한·HTTPS를 연결해야 합니다. 실제 운전 PLC 파일을 공개 저장소에 올리지 마세요.
