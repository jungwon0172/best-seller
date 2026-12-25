북타임 만드는 법

1. 고칠 곳
   data/books.json          책과 연도별 순위 (r 안에 "연도": 순위)
   content/books1~5.txt     책 소개. 번호|기분|난이도|분량|국내K·외국F|소개|왜 읽혔나|맞는 분|안 맞는 분|알아 둘 점
   content/years.txt        연도별 해설과 출처
   content/reads.txt        읽을거리 (첫 줄: 주소|분류|책 번호|제목|설명)
   pages.py                 연도별 문답, 한 권 추천, 분야 소개, 낱말 풀이, 안내 페이지
   src/                     스타일과 스크립트
2. 고친 날이면 build.py 의 DATE 와 DK 를 바꾸고, 저장소 맨 위에서 python3 build/build.py 를 실행합니다.
3. 글을 더하거나 제목을 바꿨다면 node build/og.js 로 공유 이미지를 다시 만듭니다.
4. main 에 푸시하면 Vercel 이 자동으로 배포합니다.

마지막 칸(알아 둘 점)이 있는 책만 검색에 노출하고 sitemap 에 넣습니다.
HTML 을 직접 고치면 다음에 만들 때 사라집니다.
google36f15c0e2a8cdd8a.html 과 네이버 확인 태그(build.py 의 NAVER)는 지우지 마세요.
2026년 순위표가 공개되면 books.json 에 2026 순위를 채우고 build.py 에서 2026 을 TOP10 으로 다루는 부분을 함께 고칩니다.
