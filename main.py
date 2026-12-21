import flet as ft
import requests

SERVER_URL = "https://aciq-ferma-server.onrender.com"
CANLI_KAMERA_URL = "https://youtube.com"
ADMIN_PHONE = "0557995338"
ADMIN_PIN = "2026"


def main(page: ft.Page):
    page.title = "Açıq Ferma"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 15
    page.window.width = 420
    page.window.height = 780

    current_user = {"name": "", "phone": "", "is_admin": False}

    name_field = ft.TextField(label="Adınız (Məs: Elçin)", border_radius=10)
    phone_field = ft.TextField(label="Telefon nömrəniz (Məs: 050XXXXXXX)", border_radius=10)
    pin_field = ft.TextField(
        label="🔐 Admin Şifrəsi",
        password=True,
        can_reveal_password=True,
        border_radius=10,
        visible=False,
    )

    def login_click(e):
        if not name_field.value or not phone_field.value:
            page.snack_bar = ft.SnackBar(ft.Text("Zəhmət olmasa ad və telefon nömrənizi yazın!"))
            page.snack_bar.open = True
            page.update()
            return

        entered_phone = phone_field.value.replace(" ", "")

        if entered_phone == ADMIN_PHONE:
            if not pin_field.visible:
                pin_field.visible = True
                page.snack_bar = ft.SnackBar(ft.Text("🔐 Admin girişi üçün gizli şifrəni daxil edin!"))
                page.snack_bar.open = True
                page.update()
                return
            elif pin_field.value != ADMIN_PIN:
                page.snack_bar = ft.SnackBar(ft.Text("❌ Admin şifrəsi yanlışdır! Giriş rədd edildi."))
                page.snack_bar.open = True
                page.update()
                return
            else:
                current_user["is_admin"] = True

        current_user["name"] = name_field.value
        current_user["phone"] = entered_phone
        show_main_app()

    login_view = ft.Column(
        [
            ft.Icon(ft.Icons.AGRICULTURE, size=80, color="#2d6a4f"),
            ft.Text("Açıq Ferma", size=26, weight=ft.FontWeight.BOLD, color="#1b4332"),
            ft.Text("Sovxoz Təsərrüfatı • Halal Kəsim (6 AZN / kq)", color="grey", size=13),
            ft.Container(height=10),
            name_field,
            phone_field,
            pin_field,
            ft.Button(
                "Daxil Ol",
                bgcolor="#2d6a4f",
                color="white",
                width=350,
                height=48,
                on_click=login_click,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True,
    )

    content_area = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)

    def build_home_tab():
        qty_dropdown = ft.Dropdown(
            label="Toyuq sayı",
            value="1",
            options=[
                ft.dropdown.Option("1", "1 ədəd (+2 AZN çatdırılma)"),
                ft.dropdown.Option("2", "2 ədəd (Çatdırılma PULSUZ)"),
                ft.dropdown.Option("3", "3 ədəd (Çatdırılma PULSUZ)"),
                ft.dropdown.Option("5", "5 ədəd (Çatdırılma PULSUZ)"),
            ],
            border_radius=10,
        )
        addr_input = ft.TextField(
            label="Çatdırılma ünvanı (Məs: Əhmədli / Suraxanı...)",
            multiline=True,
            min_lines=2,
            border_radius=10,
        )

        def place_order(e):
            if not addr_input.value:
                page.snack_bar = ft.SnackBar(ft.Text("Zəhmət olmasa çatdırılma ünvanını yazın!"))
                page.snack_bar.open = True
                page.update()
                return

            try:
                res = requests.post(
                    f"{SERVER_URL}/order",
                    data={
                        "name": current_user["name"],
                        "phone": current_user["phone"],
                        "address": addr_input.value,
                        "quantity": int(qty_dropdown.value),
                    },
                )
                if res.status_code == 200:
                    addr_input.value = ""
                    page.snack_bar = ft.SnackBar(
                        ft.Text("🎉 Sifarişiniz qəbul edildi! Kəsim videosu 'Profilim' bölməsində görünəcək.")
                    )
                    page.snack_bar.open = True
                    page.update()
            except Exception:
                page.snack_bar = ft.SnackBar(ft.Text("❌ Serverlə əlaqə qurulmadı."))
                page.snack_bar.open = True
                page.update()

        return ft.Column([
            ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text("🐔 Açıq Ferma", size=22, weight=ft.FontWeight.BOLD, color="#1b4332"),
                            ft.Text("📍 Sovxoz Təsərrüfatı • Halal Kəsim", size=12, color="grey"),
                        ],
                        spacing=2,
                    ),
                    ft.Container(
                        content=ft.Text("● CANLI 24/7", color="white", size=11, weight=ft.FontWeight.BOLD),
                        bgcolor="#e63946",
                        padding=8,
                        border_radius=15,
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(ft.Icons.VIDEOCAM, size=40, color="#2d6a4f"),
                        ft.Text("Fermanı Canlı İzlə (Pulsuz)", weight=ft.FontWeight.BOLD),
                        ft.Button(
                            "📹 Canlı Kameranı Aç",
                            bgcolor="#1b4332",
                            color="white",
                            on_click=lambda _: page.launch_url(CANLI_KAMERA_URL),
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                bgcolor="#e9f5db",
                padding=15,
                border_radius=12,
                alignment=ft.Alignment.CENTER,
            ),
            ft.Container(
                content=ft.Text(
                    "💰 Qiymət: 6 AZN / kq (Təxminən 2.1 – 2.2 kq)\n"
                    "🎥 Sifariş zamanı adınız çəkilərək kəsim videosu çəkilir\n"
                    "🍗 Başı, ayaqları və içalatı üstündə • Birka ilə təhvil\n"
                    "🚚 Ödəniş: Video və çəki təsdiqləndikdən sonra",
                    size=13,
                ),
                bgcolor="#f8f9fa",
                padding=12,
                border_radius=10,
            ),
            qty_dropdown,
            addr_input,
            ft.Button(
                "🔪 Təzə Kəsim Sifariş Et (6 AZN/kq)",
                bgcolor="#2d6a4f",
                color="white",
                width=400,
                height=48,
                on_click=place_order,
            ),
        ])
    def build_profile_tab():
        items = [
            ft.Row(
                [
                    ft.Text(f"👤 {current_user['name']} ({current_user['phone']})", size=16, weight=ft.FontWeight.BOLD),
                    ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: refresh_tab(1), tooltip="Yenilə"),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Divider(),
        ]

        try:
            all_orders = requests.get(f"{SERVER_URL}/orders").json()
            user_orders = [o for o in all_orders if o["phone"] == current_user["phone"]]

            if not user_orders:
                items.append(ft.Text("Hələ sifarişiniz yoxdur.", color="grey"))
            else:
                for o in reversed(user_orders):
                    details = [
                        ft.Text(f"Sifariş #{o['id']} ({o['quantity']} ədəd)", weight=ft.FontWeight.BOLD, size=15),
                        ft.Text(f"📍 Ünvan: {o['address']}", size=13),
                        ft.Text(f"Status: {o['status']}", color="#1b4332", size=13),
                    ]

                    if o["weight"] and o["total_price"]:
                        details.append(
                            ft.Text(
                                f"⚖️ Xalis Çəki: {o['weight']}  |  💳 Yekun Məbləğ: {o['total_price']}",
                                weight=ft.FontWeight.BOLD,
                                color="#d90429",
                            )
                        )

                    if o["video_url"]:
                        full_video_url = f"{SERVER_URL}{o['video_url']}"
                        details.append(
                            ft.Column([
                                ft.Text("⏳ Diqqət: Video 24 saat sonra avtomatik silinəcək.", size=11, color="orange"),
                                ft.Button(
                                    "🎥 Kəsim Videosuna Bax",
                                    bgcolor="#1b4332",
                                    color="white",
                                    on_click=lambda _, url=full_video_url: page.launch_url(url),
                                ),
                            ])
                        )

                    items.append(
                        ft.Container(
                            content=ft.Column(details),
                            bgcolor="#f8f9fa",
                            padding=12,
                            border_radius=12,
                            border=ft.Border.all(1, "#dee2e6"),
                        )
                    )
        except Exception:
            items.append(ft.Text("Məlumatlar yüklənmədi.", color="red"))

        return ft.Column(items)

    def build_admin_tab():
        items = [
            ft.Row(
                [
                    ft.Text("🚜 Fermer Paneli", size=18, weight=ft.FontWeight.BOLD, color="#1b4332"),
                    ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: refresh_tab(2)),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Text(
                "💡 Qeyd: Çəkdiyiniz kəsim videosunu AciqFerma qovluğuna atıb adını bura yazın (məs: v1.mp4)",
                size=12,
                color="grey",
            ),
        ]

        try:
            all_orders = requests.get(f"{SERVER_URL}/orders").json()
            if not all_orders:
                items.append(ft.Text("Hələ sifariş yoxdur.", color="grey"))
            else:
                for o in reversed(all_orders):
                    weight_input = ft.TextField(label="Çəki (məs: 2.15)", width=150, height=45, text_size=13)
                    file_input = ft.TextField(label="Video adı (məs: v1.mp4)", width=180, height=45, text_size=13)

                    def make_submit(order_id, w_field, f_field):
                        def on_submit(e):
                            if not w_field.value or not f_field.value:
                                page.snack_bar = ft.SnackBar(ft.Text("⚠️ Çəkini və video faylının adını yazın!"))
                                page.snack_bar.open = True
                                page.update()
                                return
                            try:
                                w_val = float(w_field.value.replace(",", "."))
                                with open(f_field.value.strip(), "rb") as f:
                                    requests.post(
                                        f"{SERVER_URL}/upload_video/{order_id}",
                                        data={"weight": w_val},
                                        files={"file": f},
                                    )
                                page.snack_bar = ft.SnackBar(
                                    ft.Text(f"✅ Sifariş #{order_id} üçün video və çəki müştəriyə göndərildi!")
                                )
                                page.snack_bar.open = True
                                refresh_tab(2)
                            except FileNotFoundError:
                                page.snack_bar = ft.SnackBar(ft.Text("❌ Bu adda video faylı tapılmadı!"))
                                page.snack_bar.open = True
                                page.update()
                            except Exception as ex:
                                page.snack_bar = ft.SnackBar(ft.Text(f"Xəta: {ex}"))
                                page.snack_bar.open = True
                                page.update()

                        return on_submit

                    items.append(
                        ft.Container(
                            content=ft.Column([
                                ft.Text(f"Sifariş #{o['id']} | {o['name']} ({o['phone']})", weight=ft.FontWeight.BOLD),
                                ft.Text(f"Say: {o['quantity']} ədəd | Ünvan: {o['address']}", size=13),
                                ft.Text(f"Status: {o['status']}", color="blue", size=12),
                                ft.Row([weight_input, file_input]),
                                ft.Button(
                                    "📹 Videonu və Çəkini Göndər",
                                    bgcolor="#d90429",
                                    color="white",
                                    on_click=make_submit(o["id"], weight_input, file_input),
                                ),
                            ]),
                            bgcolor="#fff3cd",
                            padding=12,
                            border_radius=12,
                        )
                    )
        except Exception:
            items.append(ft.Text("Serverə qoşulmaq olmadı.", color="red"))

        return ft.Column(items)

    def refresh_tab(idx):
        if idx == 0:
            content_area.controls = [build_home_tab()]
        elif idx == 1:
            content_area.controls = [build_profile_tab()]
        elif idx == 2 and current_user["is_admin"]:
            content_area.controls = [build_admin_tab()]
        page.update()

    def show_main_app():
        page.clean()
        destinations = [
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Ana Səhifə"),
            ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Profilim"),
        ]
        if current_user["is_admin"]:
            destinations.append(
                ft.NavigationBarDestination(icon=ft.Icons.ADMIN_PANEL_SETTINGS, label="Fermer Paneli")
            )

        page.navigation_bar = ft.NavigationBar(
            destinations=destinations,
            on_change=lambda e: refresh_tab(e.control.selected_index),
        )
        content_area.controls = [build_home_tab()]
        page.add(content_area)
        page.update()

    page.add(login_view)


ft.run(main)
