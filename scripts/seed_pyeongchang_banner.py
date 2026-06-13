"""
평창동 상점가 현수막 캠페인 포스트 시드 스크립트
Usage: py scripts/seed_pyeongchang_banner.py
환경변수: SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY
"""
import sys
import io
import os
from datetime import datetime, timezone, timedelta
from supabase import create_client

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("❌ SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY 환경변수를 설정하세요.")
    sys.exit(1)

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

KST = timezone(timedelta(hours=9))

POST = {
    "title": "평창동 상점가, 골목에 현수막이 걸렸습니다 — 온라인으로 한 걸음 더",
    "slug": "pyeongchang-storefront-banner-campaign",
    "category": "supermarket",
    "excerpt": "평창동 골목 곳곳에 새 현수막이 등장했습니다. '동네 가게가 온라인으로 쑥~!' 작은 변화지만, 이것이 우리 상점가가 함께 살아남는 방법입니다.",
    "content": """평창동 골목을 걷다 보면 요즘 눈에 띄는 현수막 하나가 생겼습니다.

초록 바탕에 굵고 밝은 글씨로 이렇게 쓰여 있습니다.

> **"평창동 상점가 — 동네 가게가 온라인으로 쑥~!"**

작은 동네 현수막 하나가 뭐 대단한가 싶을 수 있습니다. 그런데 저는 이 현수막을 볼 때마다 괜히 가슴이 따뜻해집니다. 누군가 골목상권을 포기하지 않았다는 증거니까요.

---

## 골목상점.kr — 평창동이 온라인으로 연결되다

현수막에는 **골목상점.kr**이라는 사이트 주소와 QR코드가 함께 인쇄되어 있습니다. 평창동·구기동·부암동·신영동 일대의 동네 가게들을 한 곳에서 볼 수 있는 온라인 마켓입니다.

특히 눈에 띄는 혜택이 있습니다. **온누리상품권 7% 할인 사용처**로 등록되어 있다는 점입니다. 온누리상품권은 전통시장과 소상공인 가맹점에서 쓸 수 있는 정부 지원 상품권인데, 7% 할인이라면 단골 손님 입장에서도 충분한 메리트가 있습니다.

---

## 함께하는 상점들

현재 이 캠페인에 함께하고 있는 가게들을 소개합니다.

- **코사마트 평창점** — 동네 장보기의 든든한 베이스
- **홈앤마트** — 생활용품부터 신선식품까지
- **페리카나치킨** — 평창동 치킨의 자존심
- **옥식당** — 오랫동안 자리를 지켜온 정겨운 밥집
- **와인다수** — 일상에 작은 여유를 더하는 와인샵

이 중에서 **페리카나치킨**과 **옥식당**은 특히 적극적인 관심을 보이며 동참하고 있습니다. 오래된 단골들의 사랑을 받아온 두 가게가 나란히 '온라인 전환'이라는 새 시도에 나선 것은 의미가 작지 않습니다.

---

## 왜 이 현수막이 반가운가

골목상권 이야기를 오래 해온 사람으로서, 저는 이런 움직임이 정말 중요하다고 생각합니다.

**온라인 전환은 더 이상 선택이 아닙니다.** 쿠팡이츠나 배달의민족이 골목 구석구석을 파고들고 있는 지금, 동네 가게들이 그저 자리를 지키는 것만으로는 한계가 있습니다. 고객이 핸드폰으로 주문하는 시대에, 동네 가게도 핸드폰 화면 안에 있어야 합니다.

그렇다고 각 가게가 혼자서 앱을 만들거나 플랫폼에 입점할 역량을 갖추기는 어렵습니다. 바로 그 지점에서 **상점가 단위의 공동 플랫폼**이 의미를 가집니다.

골목상점.kr이 지향하는 것이 그것입니다. 각자 싸우는 것이 아니라, **평창동이라는 이름으로 함께 묶여** 온라인에서도 존재감을 갖는 것.

---

## 더 많은 가게들의 참여를 기다립니다

현수막 하단에는 이런 문구도 있습니다. **참여 가맹점 모집 중** (010-6265-8549).

평창동·구기동·부암동·신영동 일대에서 장사하고 계신 분들이라면, 한번 문을 두드려보시길 권합니다. 진입 장벽이 높은 것도 아니고, 혼자 무언가를 새로 배워야 하는 것도 아닙니다. 이미 함께하고 있는 가게들과 어깨를 나란히 하는 것뿐입니다.

동네 가게들이 뭉치면, 대형 플랫폼도 쉽게 무너뜨리지 못합니다.

---

## 작은 현수막이 만드는 큰 변화

어떤 변화든 처음에는 작고 소박합니다. 초록 바탕에 굵은 글씨 현수막 하나가 평창동 골목에 걸린 것처럼요.

하지만 그 현수막 뒤에는 가게를 포기하지 않으려는 사람들의 의지가 담겨 있고, 동네를 지키고 싶다는 마음이 담겨 있습니다.

평창동 상점가가 천천히, 그러나 꾸준히 앞으로 나아가고 있습니다. 그 걸음걸음이 모여 언젠가 이 골목이 더 활기차고 풍요로운 동네로 거듭나기를 진심으로 바랍니다.

저도 그 길을 함께 걷겠습니다.

---

*골목상점.kr QR코드를 스캔하거나 직접 접속해보세요. 평창동 동네 가게들이 여러분을 기다리고 있습니다.*
""",
    "tags": ["평창동", "골목상권", "상점가", "온라인전환", "골목상점"],
    "published": True,
    "reading_time": 5,
    "cover_image": "/pyeongchang-banner-2026.jpg",
    "created_at": datetime(2026, 6, 13, 10, 0, tzinfo=KST).isoformat(),
}


def seed():
    print("=== 평창동 상점가 현수막 캠페인 포스트 삽입 ===\n")
    slug = POST["slug"]
    resp = supabase.table("posts").select("id").eq("slug", slug).execute()
    if resp.data:
        print(f"  ⏭  이미 존재: {slug}")
        return
    result = supabase.table("posts").insert(POST).execute()
    if result.data:
        print(f"  ✅ 삽입 완료: {slug}")
    else:
        print(f"  ❌ 오류: {slug} — {result}")
    print("\n완료!")


if __name__ == "__main__":
    seed()
