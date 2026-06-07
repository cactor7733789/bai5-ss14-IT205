student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def find_student(records, student_id):
    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            return index
    return -1


def input_positive_int(message):
    while True:
        try:
            value = int(input(message))

            if value > 0:
                return value

            print("Vui lòng nhập số nguyên dương!")

        except ValueError:
            print("Vui lòng nhập số nguyên dương!")


def get_status(points):
    if points < 500:
        return "Cần tích lũy thêm"
    elif points <= 1500:
        return "Thành viên tiềm năng"
    return "Thành viên ưu tú"


def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for i, student in enumerate(records, start=1):
        print(
            f"{i}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {get_status(student['current_points'])}"
        )

    print("----------------------")


def redeem_rewards(records):
    student_id = input(
        "Nhập mã học viên đổi quà: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    points = input_positive_int(
        "Nhập số điểm cần tiêu: "
    )

    student = records[index]

    if points > student["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return

    student["current_points"] -= points
    student["spent_points"] += points

    print(
        f">> Giao dịch thành công! "
        f"'{student['name']}' đã tiêu {points} điểm. "
        f"Số dư còn lại: {student['current_points']} điểm."
    )


def appeal_score(records):
    student_id = input(
        "Nhập mã học viên cần phúc khảo: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    points = input_positive_int(
        "Nhập số điểm hoàn lại: "
    )

    student = records[index]

    if points > student["spent_points"]:
        print(
            "Không thể hoàn số điểm lớn hơn "
            "tổng điểm đã tiêu!"
        )
        return

    student["spent_points"] -= points
    student["current_points"] += points
    student["refunded_points"] += points

    print(
        f">> Hoàn điểm thành công! "
        f"'{student['name']}' được cộng lại "
        f"{points} điểm."
    )


def activate_multiplier(records):
    student_id = input(
        "Nhập mã học viên nhận hệ số: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    try:
        multiplier = float(
            input(
                "Nhập hệ số nhân mới (1.0 - 3.0): "
            )
        )

        if not (1.0 <= multiplier <= 3.0):
            raise ValueError

    except ValueError:
        print(
            "Hệ số nhân không hợp lệ. "
            "Chỉ chấp nhận số từ 1.0 đến 3.0"
        )
        return

    records[index]["multiplier"] = multiplier

    print(
        f">> Đã kích hoạt hệ số x{multiplier} "
        f"cho học viên "
        f"'{records[index]['name']}'."
    )


def grade_assignment(records):
    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    base_points = input_positive_int(
        "Nhập số điểm gốc đạt được: "
    )

    student = records[index]

    earned_points = int(
        base_points * student["multiplier"]
    )

    student["current_points"] += earned_points

    print(
        f">> Hệ số hiện tại của "
        f"'{student['name']}' là "
        f"x{student['multiplier']}."
    )

    print(
        f">> Điểm thực nhận: "
        f"{earned_points}."
    )

    print(
        f">> Đã cộng {earned_points} điểm "
        f"vào tài khoản!"
    )


def display_menu():
    print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
    print("1. Hiển thị sao kê điểm số")
    print("2. Đổi điểm lấy phần thưởng")
    print("3. Phúc khảo bài thi (Hoàn điểm)")
    print("4. Kích hoạt (Hệ số nhân điểm)")
    print("5. Chấm bài (thêm điểm)")
    print("6. Thoát chương trình")
    print("=====================================================")


def main():
    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        if choice == "1":
            display_statements(student_records)

        elif choice == "2":
            redeem_rewards(student_records)

        elif choice == "3":
            appeal_score(student_records)

        elif choice == "4":
            activate_multiplier(student_records)

        elif choice == "5":
            grade_assignment(student_records)

        elif choice == "6":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()
    