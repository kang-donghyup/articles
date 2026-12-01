# 독립 기사 발행 사이트

GitHub Pages의 Jekyll 빌드와 공식 GitHub Actions로 자동 발행하는 정적 사이트입니다. `main` 브랜치만 사용합니다. 별도의 서버, 도메인, 로컬 Ruby 설치, npm, 프리뷰 브랜치가 필요 없습니다.

## 최초 1회 설정

1. GitHub에서 **공개** 빈 저장소를 만듭니다. 루트 사이트로 운영하려면 저장소 이름은 정확히 `GITHUB_USERNAME.github.io`입니다. 이미 이 이름의 사이트가 있으면 기존 저장소를 덮어쓰지 말고 다른 이름으로 새 저장소를 만드세요. 프로젝트 경로의 URL도 이 구성에서 지원합니다.
2. `_config.yml`의 `author`를 원하는 본명 표기로 수정합니다. 현재는 `강동협`입니다. 이 값이 사이트 이름과 모든 글의 저자명에 반영됩니다.
3. 압축을 푼 이 디렉터리에서 다음 명령을 실행합니다. `GITHUB_USERNAME`을 실제 GitHub 사용자 이름으로 바꾸세요. 다른 저장소 이름을 선택했다면 원격 URL에도 반영합니다.

   ```sh
   git init -b main
   git add .
   git commit -m "Initialize independent article site"
   git remote add origin https://github.com/GITHUB_USERNAME/GITHUB_USERNAME.github.io.git
   git push -u origin main
   ```

4. 저장소의 **Settings → Pages → Build and deployment → Source → GitHub Actions**를 선택합니다. GitHub가 첫 푸시를 이미 처리했을 때는 설정 전에 실행된 작업이 실패할 수 있습니다. 설정 후 **Actions → Publish articles → Run workflow → main**에서 한 번 실행하면 됩니다. 기존 워크플로가 있다면 새 템플릿을 추가하지 않습니다.
5. Actions에서 `build`와 `deploy`가 모두 성공한 후 Pages 주소를 확인합니다. `github-pages` 환경에 수동 승인 설정이 있으면 자동 배포 전에 제거해야 합니다. GitHub의 기본 토큰으로 배포하며 별도 PAT나 시크릿을 등록할 필요는 없습니다.

## 새 글 발행

`_posts/`에 Markdown 파일을 하나 추가합니다. 파일 이름은 `YYYY-MM-DD-unique-slug.md`이며 영문 소문자·숫자·하이픈으로 된 고유 슬러그를 사용합니다. 아래 형식에서 날짜는 실제 발행일/시각을, 제목과 설명은 해당 글에 맞게 수정합니다. 미래 날짜의 글은 발행하지 않습니다.

```markdown
---
title: "Article title"
date: 2026-12-02 00:00:00 +0900
description: "A concise description for the article list and web search."
---

*Optional subtitle.*

Article text starts here. Use ## for section headings and ### for subsections.
```

- 본문에 제목을 H1(`#`)으로 반복하지 않습니다. 레이아웃에서 자동으로 표시합니다.
- 한국어 원고라면 front matter에 `lang: ko`를 추가할 수 있습니다.
- 파일 이름의 슬러그가 글의 고유 주소가 됩니다. 발행 후 파일 이름의 슬러그를 바꾸면 기존 링크가 끊길 수 있으므로 유지합니다.
- 기존 글을 수정할 때는 같은 파일을 수정합니다. 의미 있는 수정이라면 `last_modified_at: 2026-12-03 09:00:00 +0900` 같은 실제 수정 날짜를 추가할 수 있습니다.
- 새로운 기사와 본문에 필요한 이미지 파일만 커밋합니다. 조사 자료, 개인 정보, 미발행 원고를 공개 저장소에 커밋하지 않습니다.

```sh
git add _posts/
git commit -m "Publish article"
git push
```

푸시 → Jekyll 빌드 → 생성 사이트 검증 → Pages 배포. 검사에 실패하면 새 버전은 배포되지 않습니다. 실패 원인은 Actions 실행 로그에서 확인할 수 있습니다. 수정해서 다시 푸시하거나 Actions에서 수동 재실행할 수 있습니다. GitHub Release나 추가 브랜치는 생성하지 않습니다.

## SEO와 검색

- 페이지별 title, description, author, canonical URL
- Open Graph 및 X 카드 메타데이터
- Article / WebSite JSON-LD
- 자동 기사 목록, XML 사이트맵 및 robots.txt
- 정적 HTML 본문, 모바일 대응, 라이트/다크 모드

사이트의 실제 origin과 base path는 GitHub Pages 설정으로부터 자동으로 받아 사용합니다. GitHub 기본 주소나 사용자 지정 도메인을 코드에 하드코딩할 필요는 없습니다.

최초 공개 후 Google Search Console의 URL 접두어 속성을 추가하고 검증한 뒤 `<사이트 주소>/sitemap.xml`을 제출하면 색인 상태를 확인할 수 있습니다. Bing Webmaster Tools도 선택적으로 사용할 수 있습니다. 사이트 확인 파일이 필요한 경우 해당 파일을 저장소 루트에 추가합니다. `github.io` 프로젝트 경로 아래의 사이트라면 robots.txt는 호스트 루트에 있어야 효력이 있으므로 루트 사이트를 권장합니다. 사이트맵은 프로젝트 경로에서도 유효합니다.

크롤러 접근을 허용하는 것은 검색 색인·검색 순위·AI 인용을 보장하지 않습니다. 이 사이트에는 자체 추천 피드, 방문자 추적, 댓글, 구독, 광고, 외부 폰트 또는 클라이언트 JavaScript가 없습니다.

## 배포 방식 변경 (선택 사항)

현재는 최종 원고만 `main`으로 푸시한다는 전제에서 자동 배포하도록 설정했습니다. 나중에 수동 발행이 필요하다면 `.github/workflows/pages.yml`에서 `push` 트리거를 제거하고 `workflow_dispatch`만 남기면 됩니다. 브랜치를 추가할 필요가 없습니다. 공개 저장소에 푸시된 원고 자체는 Pages 배포 전에도 공개되므로, 비공개 초안은 저장소에 올리지 않습니다.

## 검증 범위

`scripts/validate.py`는 생성된 HTML의 기사 누락, H1 중복, 내부 링크 및 앵커, canonical URL, JSON-LD, 사이트맵과 robots.txt를 확인한 뒤 성공했을 때만 배포를 허용합니다. 외부 인용 링크는 일시적 접근 제한 때문에 발행이 막히지 않도록 배포 과정에서 재요청하지 않습니다. 기사 내용 및 출처의 정확성은 발행 전에 별도로 검토해야 합니다.
