def summarize_book_log(
    title: str, field: str, total_pages: int, read_pages: int, killer_line: str
) -> dict:
    # 분야별 정복 포인트 매핑
    field_guides = {
        "철학": "논증의 뼈대만 남기고 쓸데없는 수사는 날려버릴 것",
        "컴퓨터": "원리 파악하고 직접 코드로 굴려보면서 체화할 것",
        "소설": "인물 선택의 이유와 판을 뒤집는 장면을 꽉 잡을 것",
        "물리학": "현상과 수식 사이의 연결고리를 끝까지 물고 늘어질 것",
        "우주": "스케일의 감각을 잡고 관측과 이론의 경계를 볼 것",
    }
    attack_point = field_guides.get(
        field.strip(), "핵심만 뽑아내서 내 머릿속 무기로 만들 것"
    )

    clean_title = title.strip()
    if not clean_title:
        raise ValueError("책 제목을 입력해야 한다.")
    if total_pages <= 0:
        raise ValueError("총 페이지 수는 1 이상이어야 한다.")
    if read_pages < 0 or read_pages > total_pages:
        raise ValueError("읽은 페이지 수는 0 이상, 총 페이지 수 이하여야 한다.")

    progress_pct = round((read_pages / total_pages) * 100, 1)
    remaining_pages = total_pages - read_pages
    status = "완독 완료" if remaining_pages == 0 else "진행 중"

    return {
        "title": clean_title,
        "field": field.strip() or "기타",
        "status": status,
        "progress_pct": progress_pct,
        "remaining_pages": remaining_pages,
        "attack_point": attack_point,
        "killer_line": killer_line.strip() or "기록된 쌉지리는 문장 없음",
    }


def run_reading_log() -> None:
    try:
        title = input("책 제목 입력 : ")
        field = input("분야 입력 (철학 / 컴퓨터 / 소설 / 물리학 / 우주 / 기타) : ")
        total_pages = int(input("총 페이지 수 입력 : "))
        read_pages = int(input("읽은 페이지 수 입력 : "))
        killer_line = input("쌉지리는 문장 입력 : ")

        log = summarize_book_log(title, field, total_pages, read_pages, killer_line)
        print(
            f"\n[{log['title']} | {log['field']} | 상태: {log['status']} | "
            f"진행률: {log['progress_pct']}% | 남은 분량: {log['remaining_pages']}쪽]"
        )
        print(f"[쌉지리는 문장: {log['killer_line']}]")
        print(f"[공략 포인트: {log['attack_point']}]")
    except ValueError as e:
        print(f"입력값 다시 확인해라. 숫자랑 범위 똑바로 넣어야 한다. ({e})")


if __name__ == "__main__":
    run_reading_log()

# 독서 기록 커밋 추가: 읽은 문장을 내 무기로 남긴다
