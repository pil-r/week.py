# 지하철 다인승 이용 요금 계산 프로그램

child_fare = 550
teen_fare = 900
adult_fare = 1550

def calculate_fare(child, teen, adult):
    child_total = child * child_fare
    teen_total = teen * teen_fare
    adult_total = adult * adult_fare
    total = child_total + teen_total + adult_total
    return child_total, teen_total, adult_total, total


print("--- 지하철 요금 계산 프로그램 ---")
print("\n- 만 6 ~ 12세는 어린이입니다.")
print("- 만 13 ~ 18세는 청소년입니다.")
print("- 만 19 ~ 64세는 어른입니다.")
print("- 인원 수에 숫자만 입력해주세요.")

try:
    child = int(input("\n어린이 인원 수: "))
    teen = int(input("청소년 인원 수: "))
    adult = int(input("어른 인원 수: "))

    if child < 0 or teen < 0 or adult < 0:
        print("인원 수는 0명 이상 입력해주세요.")
    else:
        people = child + teen + adult

        if people >= 1:
            child_total, teen_total, adult_total, total = calculate_fare(child, teen, adult)

            print("\n--- 요금 계산 결과 ---")
            print(f"전체 인원 수: {people}명")
            print(f"어린이 요금: {child_total:,}원")
            print(f"청소년 요금: {teen_total:,}원")
            print(f"어른 요금: {adult_total:,}원")
            print("------------------------")
            print(f"총 이용 요금: {total:,}원")

            # 카드 결제 및 게이트 개폐 과정
            print("\n--- 요금 결제 ---")

            while True:
                pay = input(f"총 {total:,}원을 카드로 결제하시겠습니까? (y/n): ").strip().lower()
                
                if pay == "y":
                    print(f"{total:,}원 카드 결제가 완료되었습니다.")
                    print("게이트 문이 열립니다. 통과해 주세요.")
                    break  # 올바른 입력이므로 반복 종료
                elif pay == "n":
                    print("결제가 취소되었습니다.")
                    print("결제가 완료되지 않아 게이트 문이 열리지 않습니다.")
                    break  # 올바른 입력이므로 반복 종료
                else:
                    print("잘못된 입력입니다. y 또는 n으로 다시 입력해주세요.\n")

        else:
            print("최소 1명 이상 입력해야 합니다.")

except ValueError:
    print("숫자로 정확하게 입력해주세요.")

print("\n프로그램을 종료합니다.")