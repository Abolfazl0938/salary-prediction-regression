import flet as ft
import joblib
import numpy as np


def main(page: ft.Page):
    page.title = "Salary Predictor | پیش‌بینی حقوق"
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 24

    # لود مدل Scikit-Learn
    try:
        model = joblib.load("salary_model.pkl")
    except Exception as e:
        page.add(ft.Text(f"خطا در لود فایل مدل: {e}", color="red"))
        return

    # فیلد ورودی
    exp_input = ft.TextField(
        label="Years of Experience (سال سابقه کار)",
        hint_text="مثلاً: 3.5",
        keyboard_type=ft.KeyboardType.NUMBER,
        border_radius=12,
        text_align=ft.TextAlign.RIGHT,
    )

    error_text = ft.Text(
        value="", color="redAccent", size=13, weight=ft.FontWeight.BOLD
    )
    annual_salary_text = ft.Text(
        "$ 0.00", size=26, weight=ft.FontWeight.BOLD, color="white"
    )
    monthly_salary_text = ft.Text(
        "$ 0.00 / month", size=18, weight=ft.FontWeight.W_500, color="amberAccent"
    )

    # کارت نمایش نتیجه
    result_card = ft.Card(
        elevation=4,
        visible=False,
        content=ft.Container(
            padding=20,
            border_radius=16,
            bgcolor="#1e3a8a",
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Text(
                        "Estimated Annual Salary (حقوق تخمینی سالانه)",
                        size=13,
                        color="white70",
                    ),
                    annual_salary_text,
                    ft.Divider(color="white24"),
                    ft.Text(
                        "Estimated Monthly (معادل ماهانه)", size=12, color="white60"
                    ),
                    monthly_salary_text,
                ],
            ),
        ),
    )

    def on_predict_click(e):
        error_text.value = ""
        val_str = exp_input.value.strip() if exp_input.value else ""

        if not val_str:
            error_text.value = "⚠️ لطفاً سابقه کار را وارد کنید."
            result_card.visible = False
            page.update()
            return

        try:
            exp = float(val_str)
            if exp < 0:
                error_text.value = "⚠️ سابقه کار نمی‌تواند منفی باشد!"
                result_card.visible = False
                page.update()
                return
            if exp > 50:
                error_text.value = "⚠️ لطفاً عددی زیر ۵۰ سال وارد کنید."
                result_card.visible = False
                page.update()
                return

            # پیش‌بینی با مدل Scikit-Learn
            pred_annual = float(model.predict(np.array([[exp]]))[0])
            pred_monthly = pred_annual / 12

            annual_salary_text.value = f"${pred_annual:,.2f}"
            monthly_salary_text.value = f"${pred_monthly:,.2f} / mo"
            result_card.visible = True

        except ValueError:
            error_text.value = "⚠️ لطفاً فقط عدد معتبر وارد کنید."
            result_card.visible = False

        page.update()

    # دکمه پایدار و سازگار با همه نسخه‌ها
    predict_btn = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "تخمین حقوق", color="white", size=16, weight=ft.FontWeight.BOLD
                ),
            ],
        ),
        bgcolor="#2563eb",
        border_radius=12,
        padding=14,
        width=380,
        alignment=ft.Alignment(0, 0),
        on_click=on_predict_click,
        ink=True,
    )

    # چینش المان‌های صفحه
    page.add(
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=16,
            controls=[
                ft.Text("💼 Salary Prediction App", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("بر اساس رگرسیون خطی ساده", size=13, color="grey"),
                ft.Divider(height=10, color="transparent"),
                exp_input,
                error_text,
                predict_btn,
                ft.Divider(height=15, color="transparent"),
                result_card,
            ],
        )
    )


if __name__ == "__main__":
    if hasattr(ft, "app"):
        ft.app(target=main)
    else:
        ft.run(main)
