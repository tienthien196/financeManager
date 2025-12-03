# finance_pro_refactor.py
# pylint: disable=too-few-public-methods, invalid-name
"""
Ứng dụng quản lý tài chính cá nhân hoàn chỉnh – PyQt6
- Dashboard, Giao dịch, Ngân sách, Vay nợ CRUD, Gia đình Visual-Node
- Right-click context menu, Profile dropdown
=> Toàn bộ trong 1 file, chạy trực tiếp
"""
import sys
import random
from datetime import datetime
from typing import List, Dict


from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtCharts import *

# -------------------------------------------------
#  CYBER-FINANCE COMPLETE MAIN-WINDOW STYLE
#  (dark glass + neon cyan / pink + radial spot-light)
# -------------------------------------------------

# -------------------------------------------------
#  CYBER-LIGHT  –  pastel gradient + soft glass
# -------------------------------------------------

TEST_COLOR = "#242424FF"
T_COLOR = "rgba(255,255,255,0.05)"

# -------------------------------------------------
#  3. List/Table – glass card + neon hover
# -------------------------------------------------
TX_LIST_STYLE = """
QListWidget{
    background: #E2F0D5FF;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 15px;
    color: white;
    padding: 10px;
}
QListWidget::item{
    background: #ECC8EEFF;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    padding: 15px;
    margin: 5px;
}
QListWidget::item:hover{
    background: rgba(255, 255, 255, 0.15);
    border: 1px solid #3498db;
}
QListWidget::item:selected{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #3498db,
                                stop:1 #2980b9);
    border: 1px solid #5dade2;
}
"""

MAIN_WINDOW_STYLE = """


/* ---------- 1. Main window radial spotlight ---------- */
QMainWindow {
    background: qradialgradient(cx:0.5, cy:0, radius:1.5, fx:0.5, fy:0,
                                stop:0.2 #5EFBC4,
                                stop:0.1 #DF8B99);
}

/* ---------- 2. Global fonts & selections ---------- */
QWidget {
    color: #ECC8EEFF;
    font-family: 'Segoe UI', sans-serif;
    font-size: 14px;
    selection-background-color: #ECC8EEFF;
    selection-color: #ECC8EEFF;
}

/* ---------- 3. Scroll-bar minimal ---------- */
QScrollBar:vertical {
    border: none;
    background: rgba(0,0,0,0.1);
    width: 8px;
    border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                                stop:0 #2c3e50, stop:1 #6BC9EB);
    min-height: 20px;
    border-radius: 4px;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical { height: 0px; }

/* ---------- 4. Tab-bar neon glow ---------- */
QTabWidget::pane {
    border: 1px;
    background: #242424FF;
    border-radius: 15px;
    top: -1px;
}
QTabBar::tab {
    background: transparent;
    color: #E9F9F1;
    padding: 10px 20px;
    margin-right: 5px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 20x;
    border: 1px solid transparent;
}
QTabBar::tab:hover {
    background: #EBE46B;
    color: TXT_WHITE;
    border: 1px solid rgba(255,255,255,0.1);
}
QTabBar::tab:selected {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 #FFAD42, stop:1 #EB6BB4);
    color: #000000;
    border: none;
}

/* ---------- 5. Combo-box (glass + neon border) ---------- */
QComboBox {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 #FFAD42, stop:1 #EB6BB4);
    border: 2px solid rgba(0,242,96,0.35);
    border-radius: 10px;
    padding: 10px 14px;
    color: TXT_WHITE;
    min-width: 180px;
}
QComboBox::drop-down {
    border: none;
    width: 30px;
}
QComboBox::down-arrow {
    image: none;   /* có thể thay bằng icon mũi tên tùy thích */
}
QComboBox:hover {
    border: 2px solid NEON_PINK;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 BG_CARD_HVR, stop:1 BG_CARD);
}
QComboBox::on {   /* khi dropdown mở */
    border: 2px solid NEON_CYAN;
    background: BG_CARD_HVR;
}
QComboBox QAbstractItemView {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 BG_CARD, stop:1 BG_CARD_HVR);
    border: 1px solid NEON_CYAN;
    border-radius: 8px;
    selection-background-color: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                                stop:0 NEON_PINK, stop:1 NEON_CYAN);
    selection-color: #000000;
    padding: 4px;
}
QComboBox::item {
    padding: 8px;
    height: 32px;
}
QComboBox::item:selected {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 #E2A7E4FF, stop:1 #E2A7E4FF);
    color: #000000;
}

/* ---------- 6. Frame/Card glass ---------- */


QLabel {
    background: transparent;
    border: none;
}

/* ---------- 7. Neon buttons ---------- */
QPushButton {
    background-color: rgba(255,255,255,0.05);
    color: TXT_WHITE;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: 600;
}
QPushButton:hover {
    background-color: rgba(0,242,96,0.1);
    border: 1px solid NEON_CYAN;
    color: NEON_CYAN;
}
QPushButton:pressed {
    background-color: NEON_CYAN;
    color: #000000;
}

/* ---------- 8. Dark table ---------- */
QTableWidget {
    background-color: rgba(17,22,37,0.6);

    border-radius: 10px;

}
QHeaderView::section {
    background-color: #ECC8EEFF;
    color: #ECC8EEFF;
    padding: 12px;
    border: none;

    font-weight: bold;
}
QTableWidget::item {
    padding: 5px;

}
QTableWidget::item:selected {
    background: rgba(225,0,255,0.15);
    color: TXT_WHITE;
    border-left: 2px solid NEON_PINK;
}

/* ---------- 9. Floating line-edit ---------- */
QLineEdit {
    background: rgba(0, 0, 0, 0.3);
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 15px;
    color: #FFFFFF;               /* TXT_WHITE → trắng tinh */
    selection-background-color: #FF00FF;  /* NEON_PINK → hồng neon chuẩn */
}
QLineEdit:focus {
    border: 1px solid #00FFFF;    /* NEON_CYAN → xanh cyan neon */
    background: rgba(0, 242, 96, 0.05);  /* Giữ nguyên vì đã là RGBA cụ thể */
}

/* ---------- 10. Glass context menu ---------- */
QMenu {
    background-color: rgba(17,22,37,0.95);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    padding: 5px;
}
QMenu::item {
    padding: 8px 25px;
    border-radius: 6px;
    color: TXT_WHITE;
}
QMenu::item:selected {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                                stop:0 NEON_BLUE, stop:1 NEON_PINK);
}
QMenu::separator {
    height: 1px;
    background: rgba(255,255,255,0.1);
    margin: 4px 10px;
}
"""



# -------------------------------------------------
#  2. Bright combo – hồng nhạt / vàng nhạt
# -------------------------------------------------
FINANCE_COMBO = """
QComboBox{
    background: #FFF9C4;          /* vàng nhạt */
    border: 2px solid #FFECB3;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 14px;
    color: #263238;
    min-width: 180px;
}
QComboBox::drop-down{
    border: none;
    width: 30px;
}
QComboBox::down-arrow{
    width: 16px;
    height: 16px;
    image: none;                 /* mũi tên Unicode */
}
QComboBox:hover{
    border: 2px solid #FF6B35;   /* cam neon */
    background: #FFE0B2;
}
QComboBox::on{
    border: 2px solid #FF6B35;
    background: #FFFFFF;
}
QComboBox QAbstractItemView{
    background: #FFFFFF;
    border: 1px solid #FF6B35;
    border-radius: 8px;
    selection-background-color: #FF6B35;
    selection-color: #FFFFFF;
    padding: 4px;
}
QComboBox::item{
    padding: 8px;
    height: 32px;
}
QComboBox::item:selected{
    background: #FF6B35;
    color: #FFFFFF;
}
"""

# -------------------------------------------------
#  2. Context menu – glass + rounded + glow
# -------------------------------------------------
CONTEXT_STYLE = """
QMenu{
    background: rgba(48, 43, 99, 0.85);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 8px;
}
QMenu::item{
    padding: 10px 24px;
    border-radius: 8px;
}
QMenu::item:selected{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #3498db,
                                stop:1 #2980b9);
}
QMenu::separator{
    height: 1px;
    background: rgba(255, 255, 255, 0.2);
    margin: 4px 0;
}
"""



BRIGHT_COMBO = """
QComboBox{
    background: #E3F2FD;
    border: 2px solid #BBDEFB;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 14px;
    color: #263238;
    min-width: 180px;
}
QComboBox::drop-down{
    border: none;
    width: 30px;
}
QComboBox::down-arrow{
    image: url(:/icons/arrow-down.png);   /* nếu có icon mũi tên */
}
QComboBox:hover{
    border: 2px solid #FF6B35;
    background: #BBDEFB;
}
QComboBox::on{
    border: 2px solid #FF6B35;
    background: #FFFFFF;
}
QComboBox QAbstractItemView{
    background: #FFFFFF;
    border: 1px solid #FF6B35;
    border-radius: 8px;
    selection-background-color: #FF6B35;
    selection-color: #FFFFFF;
    padding: 4px;
}
QComboBox::item{
    padding: 8px;
    height: 32px;
}
QComboBox::item:selected{
    background: #FF6B35;
    color: #FFFFFF;
}
"""

# ---------------- DATA ----------------
class FinanceData:
    def __init__(self) -> None:
        self.transactions: list[dict] = []
        self.categories = {
            '🍔 Ăn uống': '#FF6B6B', '🚗 Di chuyển': '#4ECDC4', '🏠 Nhà ở': '#45B7D1',
            '💊 Sức khỏe': '#96CEB4', '🎮 Giải trí': '#FFEAA7', '👕 Mua sắm': '#DDA15E',
            '📚 Học tập': '#A8DADC', '💰 Thu nhập': '#2ECC71', '💳 Vay nợ': '#E74C3C',
            '🎉 Sự kiện': "#B759DC"
        }
        self.balance = 15_000_000
        self.savings = 5_000_000
        self.debt = 2_000_000
        self.monthly_budget = 10_000_000
        self.budget_goals: dict = {}

# ---------------- WIDGETS ----------------
class ModernButton(QPushButton):
    def __init__(self, text: str, color: str = '#3498db') -> None:
        super().__init__(text)
        self.color = color
        self.setStyleSheet(f"""
            QPushButton{{
                background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 {color},stop:1 {self._adj(color,-20)});
                color:white;border:none;padding:12px 24px;border-radius:8px;font-weight:bold;font-size:14px;
            }}
            QPushButton:hover{{
                background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 {self._adj(color,20)},stop:1 {color});
            }}
            QPushButton:pressed{{background:{self._adj(color,-30)};}}
        """)

    @staticmethod
    def _adj(hex_color: str, amount: int) -> str:
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
        r = max(0, min(255, r + amount))
        g = max(0, min(255, g + amount))
        b = max(0, min(255, b + amount))
        return f'#{r:02x}{g:02x}{b:02x}'

class StatCard(QFrame):
    def __init__(self, title: str, value: str, icon: str, color: str, trend: str | None = None) -> None:
        super().__init__()
        self.setStyleSheet("""
            QFrame{background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 rgba(255,255,255,0.1),stop:1 rgba(255,255,255,0.05));
            border-radius:15px;border:1px solid rgba(255,255,255,0.1);padding:20px;}
        """)
        lay = QVBoxLayout()

        header = QHBoxLayout()
        ttl = QLabel(title)
        ttl.setStyleSheet("color:#A0A0A0;font-size:13px;")
        ico = QLabel(icon)
        ico.setStyleSheet("font-size:24px;")
        header.addWidget(ttl)
        header.addStretch()
        header.addWidget(ico)

        val = QLabel(value)
        val.setStyleSheet(f"color:{color};font-size:28px;font-weight:bold;")
        lay.addLayout(header)
        lay.addWidget(val)
        if trend:
            tr = QLabel(trend)
            tr_color = '#2ECC71' if '+' in trend else '#E74C3C'
            tr.setStyleSheet(f"color:{tr_color};font-size:12px;")
            lay.addWidget(tr)
        self.setLayout(lay)
        self.setMinimumHeight(120)


# -------------------------------------------------
#  NEW DASHBOARD  (infographic style)
# -------------------------------------------------
class DashboardTab(QWidget):
    def __init__(self, data: FinanceData) -> None:
        super().__init__()
        self.data = data
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._live_reload)
        self._timer.start(3_000)          # refresh mỗi 3s
        self.init_ui()

    # ----------  UI  ----------
    def init_ui(self) -> None:
        main = QVBoxLayout()
        main.setSpacing(25)

        # 4 infographic cards
        cards = QHBoxLayout()
        cards.setSpacing(20)
        self._make_card(cards, "Số dư",    self.data.balance, "💰", "#00F5A0", "+12.5%")
        self._make_card(cards, "Chi tiêu", 3_500_000,        "💸", "#FF0849", "+8.2%")
        self._make_card(cards, "Tiết kiệm", self.data.savings,"🏦", "#3498DB", "+5.1%")
        self._make_card(cards, "Nợ còn lại", self.data.debt,  "⚠️", "#F9D423")
        main.addLayout(cards)

        # Charts row
        charts = QHBoxLayout()
        charts.setSpacing(20)
        charts.addWidget(self._pie_chart(), 1)
        charts.addWidget(self._line_chart(),1)
        main.addLayout(charts)

        self.setLayout(main)

    # ----------  4 CARDS  ----------
    def _make_card(self, parent_layout, title, value, icon, color, trend=None):
        card = QFrame()
        card.setFixedHeight(160)
        card.setStyleSheet(f"""
            QFrame{{
                background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 {color},stop:1 {self._darken(color,30)});
                border-radius:20px;
            }}
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(color))
        shadow.setOffset(0, 8)
        card.setGraphicsEffect(shadow)

        lo = QVBoxLayout(card)
        lo.setContentsMargins(25, 20, 25, 20)

        # header
        header = QHBoxLayout()
        header.addWidget(QLabel(f"<b style='font-size:18px;color:white;'>{title}</b>"))
        header.addStretch()
        ico = QLabel(icon)
        ico.setStyleSheet("font-size:32px;background:transparent;")
        header.addWidget(ico)
        lo.addLayout(header)

        # value
        val = QLabel(f"{value:,.0f} ₫")
        val.setStyleSheet("font-size:32px;font-weight:bold;color:white;padding-top:10px;")
        lo.addWidget(val)

        if trend:
            tr = QLabel(trend)
            tr.setStyleSheet("font-size:14px;color:#FFFFFF;")
            lo.addWidget(tr)

        parent_layout.addWidget(card)

    # ----------  PIE CHART  ----------
    def _pie_chart(self) -> QFrame:
        series = QPieSeries()
        sample = [("🍔 Ăn uống", 35), ("🚗 Di chuyển", 20),
                  ("🏠 Nhà ở", 25), ("🎮 Giải trí", 12), ("💊 Khác", 8)]
        for lbl, val in sample:
            sl = series.append(lbl, val)
            sl.setLabelVisible(True)
            sl.setLabelColor(Qt.GlobalColor.white)

        colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFEAA7", "#DDA15E"]
        for i, sl in enumerate(series.slices()):
            sl.setBrush(QColor(colors[i]))

        chart = QChart()
        chart.addSeries(series)
        chart.setBackgroundVisible(False)
        chart.legend().setLabelColor(Qt.GlobalColor.white)
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setAnimationDuration(800)

        view = QChartView(chart)
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        view.setStyleSheet("background:transparent;")

        cont = QFrame()
        cont.setStyleSheet("""QFrame{background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);
                                border-radius:18px;padding:15px;}""")
        lo = QVBoxLayout(cont)
        lo.addWidget(QLabel("📊 Phân tích chi tiêu"))
        lo.addWidget(view)
        return cont

    def create_trend_chart(self) -> QChartView:
        # --- dữ liệu mẫu ---
        series = QSplineSeries()          # đường cong mượt
        data = [random.randint(300_000, 800_000) for _ in range(7)]
        for i, v in enumerate(data):
            series.append(i, v)

        # --- pen style ---
        pen = QPen(QColor("#00F5A0"))
        pen.setWidth(3)
        series.setPen(pen)

        # --- marker ---
        series.setPointLabelsVisible(True)
        series.setPointLabelsFormat("@yPoint ₫")
        series.setPointLabelsColor(Qt.GlobalColor.white)

        # --- gradient fill ---
        grad = QLinearGradient(0, 0, 0, 1)
        grad.setCoordinateMode(QLinearGradient.CoordinateMode.ObjectBoundingMode)
        grad.setColorAt(0.0, QColor(0, 245, 160, 150))
        grad.setColorAt(1.0, QColor(0, 245, 160, 0))

        # --- chart ---
        chart = QChart()
        chart.addSeries(series)
        chart.setBackgroundVisible(False)
        chart.setPlotAreaBackgroundBrush(QBrush(grad))
        chart.setPlotAreaBackgroundVisible(True)

        # --- axis ---
        axis_x = QValueAxis()
        axis_x.setRange(0, 6)
        axis_x.setLabelsColor(Qt.GlobalColor.white)

        axis_y = QValueAxis()
        axis_y.setRange(0, 1_000_000)
        axis_y.setLabelsColor(Qt.GlobalColor.white)

        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_x)
        series.attachAxis(axis_y)

        # --- view ---
        view = QChartView(chart)
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        view.setStyleSheet("background:transparent;")

        # --- glow + shadow ---
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 245, 160, 200))
        shadow.setOffset(0, 8)
        view.setGraphicsEffect(shadow)

        return view


    # ----------  LINE CHART  ----------
    def _line_chart(self) -> QFrame:
        trend_chart = self.create_trend_chart()

        cont = QFrame()
        cont.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.05);
                border-radius: 15px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                padding: 15px;
            }
        """)
        lo = QVBoxLayout(cont)
        lo.addWidget(QLabel("📈 Xu hướng chi tiêu"))
        lo.addWidget(trend_chart)
        return cont

    # ----------  UTILS  ----------
    def _darken(self, hex_color: str, amount: int) -> str:
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
        r = max(0, min(255, r - amount))
        g = max(0, min(255, g - amount))
        b = max(0, min(255, b - amount))
        return f'#{r:02x}{g:02x}{b:02x}'

    def _live_reload(self):
        # giả lập thay đổi số liệu
        self.data.balance += random.randint(-50_000, 150_000)
        self.data.savings += random.randint(0, 50_000)
        # (nếu cần cập nhật giao diện thực, emit signal hoặc refresh label ở đây)

class TransactionTab(QWidget):
    def __init__(self, data: FinanceData) -> None:
        super().__init__()
        self.data = data
        self.init_ui()

    def init_ui(self) -> None:
        lo = QVBoxLayout()
        header = QHBoxLayout()
        header.addWidget(QLabel("💳 Quản lý giao dịch"))
        header.addStretch()
        add = ModernButton("➕ Thêm giao dịch", "#2ECC71")
        add.clicked.connect(self._add_tx_dlg)
        header.addWidget(add)
        lo.addLayout(header)

        # Filter
        filter_lo = QHBoxLayout()
        self.date_filter = QComboBox()
        self.date_filter.addItems(["Tất cả", "Hôm nay", "Tuần này", "Tháng này"])
        self.date_filter.setStyleSheet("background:rgba(255,255,255,.1);color:white;border-radius:8px;padding:8px;")
        self.cat_filter = QComboBox()
        self.cat_filter.addItem("🔍 Tất cả danh mục")
        self.cat_filter.addItems(list(self.data.categories.keys()))
        self.cat_filter.setStyleSheet(self.date_filter.styleSheet())
        filter_lo.addWidget(self.date_filter)
        filter_lo.addWidget(self.cat_filter)
        filter_lo.addStretch()
        self.date_filter.currentTextChanged.connect(self._apply_filter)
        self.cat_filter.currentTextChanged.connect(self._apply_filter)
        lo.addLayout(filter_lo)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Ngày", "Danh mục", "Số tiền", "Ghi chú", "Xóa"])
        self.table.setStyleSheet(TX_LIST_STYLE)
        self.table.horizontalHeader().setStretchLastSection(True)
        lo.addWidget(self.table)

        self.setLayout(lo)
        self._load_sample()

    def _load_sample(self) -> None:
        sample = [
            {"date": "02/12/2024", "cat": "🍔 Ăn uống", "amt": -150_000, "note": "Ăn trưa"},
            {"date": "01/12/2024", "cat": "💰 Thu nhập", "amt": 10_000_000, "note": "Lương"},
            {"date": "02/12/2024", "cat": "🚗 Di chuyển", "amt": -50_000, "note": "Grab"},
        ]
        for tx in sample:
            self.data.transactions.append(tx)
        self._apply_filter()

    def _add_tx_dlg(self) -> None:
        d = QDialog(self)
        d.setWindowTitle("Thêm giao dịch")
        d.setMinimumWidth(400)
        d.setStyleSheet(BRIGHT_COMBO)
        lo = QVBoxLayout()
        date_e = QLineEdit(datetime.now().strftime("%d/%m/%Y"))
        cat_c = QComboBox()
        cat_c.addItems(list(self.data.categories.keys()))
        amt_e = QLineEdit()
        note_e = QLineEdit()
        for w, lbl in zip([date_e, cat_c, amt_e, note_e], ["📅 Ngày", "📂 Danh mục", "💰 Số tiền", "📝 Ghi chú"]):
            lo.addWidget(QLabel(lbl))
            lo.addWidget(w)
        btn = QHBoxLayout()
        save = ModernButton("💾 Lưu", "#2ECC71")
        cancel = ModernButton("❌ Hủy", "#E74C3C")
        save.clicked.connect(lambda: (self.data.transactions.append({"date": date_e.text(), "cat": cat_c.currentText(), "amt": int(amt_e.text() or 0), "note": note_e.text()}), d.accept(), self._apply_filter()))
        cancel.clicked.connect(d.reject)
        btn.addWidget(save)
        btn.addWidget(cancel)
        lo.addLayout(btn)
        d.setLayout(lo)
        d.exec()

    def _apply_filter(self) -> None:
        self.table.setRowCount(0)
        date_filter = self.date_filter.currentText()
        cat_filter = self.cat_filter.currentText()
        for tx in self.data.transactions:
            if date_filter == "Hôm nay" and tx["date"] != datetime.now().strftime("%d/%m/%Y"):
                continue
            if date_filter == "Tuần này" and not self._in_week(tx["date"]):
                continue
            if date_filter == "Tháng này" and not self._in_month(tx["date"]):
                continue
            if cat_filter != "🔍 Tất cả danh mục" and tx["cat"] != cat_filter:
                continue
            self._add_row(tx)

    def _in_week(self, d: str) -> bool:
        today = datetime.now()
        d_obj = datetime.strptime(d, "%d/%m/%Y")
        start = today - timedelta(days=today.weekday())
        end = start + timedelta(days=6)
        return start <= d_obj <= end

    def _in_month(self, d: str) -> bool:
        return d[3:] == datetime.now().strftime("%m/%Y")

    def _add_row(self, tx: dict) -> None:
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(tx["date"]))
        self.table.setItem(row, 1, QTableWidgetItem(tx["cat"]))
        amt = QLabel(f'{tx["amt"]:+,.0f}đ')
        amt.setStyleSheet("color:#2ECC71;" if tx["amt"] > 0 else "color:#E74C3C;")
        self.table.setCellWidget(row, 2, amt)
        self.table.setItem(row, 3, QTableWidgetItem(tx["note"]))
        del_btn = QPushButton("❌")
        del_btn.setFixedSize(30, 30)
        del_btn.clicked.connect(lambda: (self.data.transactions.remove(tx), self._apply_filter()))
        self.table.setCellWidget(row, 4, del_btn)
    # endregion


class BudgetTab(QWidget):
    def __init__(self, data: FinanceData) -> None:
        super().__init__()
        self.data = data
        self.init_ui()

    def init_ui(self) -> None:
        lo = QVBoxLayout()
        ttl = QLabel("🎯 Ngân sách & Mục tiêu")
        ttl.setStyleSheet("color:white;font-size:20px;font-weight:bold;")
        lo.addWidget(ttl)

        # Input mục tiêu
        input_lo = QHBoxLayout()
        self.cat_c = QComboBox()
        self.cat_c.addItems([k for k in self.data.categories.keys() if k != '💰 Thu nhập'])
        self.cat_c.setStyleSheet("background:rgba(255,255,255,.1);color:white;border-radius:8px;padding:8px;")
        self.amount_e = QLineEdit()
        self.amount_e.setPlaceholderText("Số tiền mục tiêu")
        self.amount_e.setStyleSheet(self.cat_c.styleSheet())
        self.period_c = QComboBox()
        self.period_c.addItems(["Tháng", "Tuần", "Ngày"])
        self.period_c.setStyleSheet(self.cat_c.styleSheet())
        add_btn = ModernButton("➕ Thêm mục tiêu", "#2ECC71")
        add_btn.clicked.connect(self._add_goal)
        for w in [self.cat_c, self.amount_e, self.period_c, add_btn]:
            input_lo.addWidget(w)
        lo.addLayout(input_lo)

        # Hiển thị mục tiêu
        self.goals_list = QListWidget()
        self.goals_list.setStyleSheet(TX_LIST_STYLE)
        lo.addWidget(self.goals_list)
        self._load_goals()

        # Progress
        frm = QFrame()
        frm.setStyleSheet("background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);border-radius:15px;padding:20px;")
        l = QVBoxLayout()
        l.addWidget(QLabel("💰 Ngân sách tháng này"))
        spent = 3_500_000
        budget = self.data.monthly_budget
        pc = int(spent / budget * 100)
        l.addWidget(QLabel(f"{spent:,.0f}đ / {budget:,.0f}đ ({pc}%)"))
        bar = QProgressBar()
        bar.setValue(pc)
        bar.setStyleSheet("""
            QProgressBar{border:none;background:rgba(255,255,255,.1);border-radius:10px;height:20px;text-align:center;}
            QProgressBar::chunk{background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #FF6B6B,stop:1 #E74C3C);border-radius:10px;}
        """)
        l.addWidget(bar)
        frm.setLayout(l)
        lo.addWidget(frm)
        lo.addStretch()
        self.setLayout(lo)

    def _add_goal(self) -> None:
        cat = self.cat_c.currentText()
        amt = int(self.amount_e.text() or 0)
        period = self.period_c.currentText()
        self.data.budget_goals[cat] = {"amount": amt, "period": period}
        self._load_goals()

    def _load_goals(self) -> None:
        self.goals_list.clear()
        for cat, info in self.data.budget_goals.items():
            item = QListWidgetItem(f"{cat} – {info['amount']:,.0f}đ / {info['period']}")
            self.goals_list.addItem(item)

# ----------------------------  DEBT MODEL  ----------------------------
class DebtModel:
    def __init__(self) -> None:
        self.records: List[Dict] = []

    def add(self, r: Dict) -> None:
        r["id"] = len(self.records)
        self.records.append(r)

    def delete(self, _id: int) -> None:
        self.records = [r for r in self.records if r["id"] != _id]

# ----------------------------  DEBT MODEL  ----------------------------
class DebtModel:
    def __init__(self) -> None:
        self.records: List[Dict] = []

    def add(self, r: Dict) -> None:
        r["id"] = len(self.records)
        self.records.append(r)

    def update(self, _id: int, **kwargs) -> None:
        for r in self.records:
            if r["id"] == _id:
                r.update(kwargs)
                break

    def delete(self, _id: int) -> None:
        self.records = [r for r in self.records if r["id"] != _id]


# ----------------------------  ITEM WIDGET  ----------------------------
class DebtItemWidget(QWidget):
    """1 dòng trong list – hiển thị icon, tên, mô tả, thanh tiến trình, số tiền"""
    clicked = pyqtSignal(int)
    editRequested = pyqtSignal(int)

    def __init__(self, rec: Dict, parent=None) -> None:
        super().__init__(parent)
        self.rec = rec
        self.setMouseTracking(True)
        self._hover = False
        self.init_ui()

    def init_ui(self):
        lo = QHBoxLayout(self)
        lo.setContentsMargins(10, 10, 10, 10)

        # Icon
        self.icon_lbl = QLabel(self.rec.get("icon", "📄"))
        self.icon_lbl.setFixedSize(36, 36)
        self.icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_lbl.setStyleSheet("font-size:20px;background:transparent;")
        lo.addWidget(self.icon_lbl)

        # Text block
        text_block = QVBoxLayout()
        self.name_lbl = QLabel(self.rec["name"])
        self.name_lbl.setStyleSheet("color:white;font-weight:bold;font-size:14px;")
        self.desc_lbl = QLabel(self.rec.get("note", "")[:40] + ("..." if len(self.rec.get("note", "")) > 40 else ""))
        self.desc_lbl.setStyleSheet("color:#aaa;font-size:12px;")
        text_block.addWidget(self.name_lbl)
        text_block.addWidget(self.desc_lbl)

        # Thanh tiến trình
        self.bar = QProgressBar()
        self.bar.setTextVisible(False)
        self.bar.setFixedHeight(6)
        self.bar.setStyleSheet("""
            QProgressBar{background:rgba(255,255,255,.1);border-radius:3px;}
            QProgressBar::chunk{background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #2ECC71,stop:1 #3498DB);border-radius:3px;}
        """)
        # giả lập % đã trả = 0 nếu chưa có dữ liệu
        paid_pct = self.rec.get("paid_pct", 0)
        self.bar.setValue(int(paid_pct))
        text_block.addWidget(self.bar)

        lo.addLayout(text_block)

        lo.addStretch()

        # Số tiền
        amt = self.rec["amount"]
        self.amt_lbl = QLabel(f"{amt:+,.0f} ₫")
        self.amt_lbl.setStyleSheet("color:#E74C3C;" if self.rec["type"] == "vay" else "color:#2ECC71;")
        lo.addWidget(self.amt_lbl)

        # Nút xóa
        del_btn = QPushButton("❌")
        del_btn.setFixedSize(28, 28)
        del_btn.clicked.connect(lambda: self.parentWidget().parentWidget().parentWidget().parentWidget().parentWidget().model.delete(self.rec["id"]))
        del_btn.clicked.connect(lambda: self.parentWidget().parentWidget().parentWidget().parentWidget().parentWidget()._refresh())
        lo.addWidget(del_btn)

        # Hiệu ứng hover
        self.setStyleSheet("background:rgba(255,255,255,.05);border-radius:10px;margin:3px;")
        self.setGraphicsEffect(self._shadow())

    def _shadow(self):
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 120))
        shadow.setOffset(3, 3)
        return shadow

    def enterEvent(self, event):
        self._hover = True
        self.setStyleSheet("background:rgba(255,255,255,.1);border-radius:10px;margin:3px;")
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hover = False
        self.setStyleSheet("background:rgba(255,255,255,.05);border-radius:10px;margin:3px;")
        super().leaveEvent(event)

    def mouseDoubleClickEvent(self, event):
        self.editRequested.emit(self.rec["id"])
        super().mouseDoubleClickEvent(event)


# ----------------------------  DEBT WIDGET  ----------------------------
class DebtTab(QWidget):
    def __init__(self, data: FinanceData) -> None:
        super().__init__()
        self.data = data
        self.model = DebtModel()
        self._selected_id: int | None = None
        self._detail_labels: Dict[str, QLabel] = {}
        self.init_ui()

    # region UI
    def init_ui(self) -> None:
        lo = QHBoxLayout(self)

        # --- Left panel: danh sách khoản vay ---
        left = QVBoxLayout()
        title_left = QLabel("📥 Các khoản vay")
        title_left.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        left.addWidget(title_left)

        add_btn = ModernButton("➕ Thêm khoản vay", "#2ECC71")
        add_btn.clicked.connect(self._add_dlg)
        left.addWidget(add_btn)

        self.left_list = QListWidget()
        self.left_list.setStyleSheet("""
            QListWidget{background:#1e1e2f;border:none;border-radius:10px;padding:5px;}
            QListWidget::item{background:transparent;border:none;margin:4px 0;}
        """)
        self.left_list.itemClicked.connect(self._on_left_click)
        left.addWidget(self.left_list)

        lo.addLayout(left, 1)

        # --- Right panel: chi tiết + biểu đồ ---
        right = QVBoxLayout()

        detail_gb = QGroupBox("📄 Chi tiết khoản vay")
        detail_gb.setStyleSheet("QGroupBox{color:white;font-size:15px;font-weight:bold;}")
        detail_lo = QFormLayout()
        fields = ["Tên", "Loại", "Số tiền", "Lãi suất (%)", "Kỳ hạn (tháng)",
                  "% trả góp", "Ngày đáo hạn", "Ghi chú"]
        for f in fields:
            lbl = QLabel("–")
            lbl.setStyleSheet("color:#ccc;font-size:14px;")
            self._detail_labels[f] = lbl
            detail_lo.addRow(f"{f}:", lbl)
        detail_gb.setLayout(detail_lo)
        right.addWidget(detail_gb)

        self.chart_view = self._build_empty_chart()
        right.addWidget(self.chart_view, stretch=2)

        lo.addLayout(right, 2)
        self._refresh()
    # endregion

    # region CRUD
    def _refresh(self) -> None:
        self.left_list.clear()
        for r in self.model.records:
            it = QListWidgetItem()
            w = DebtItemWidget(r)
            w.editRequested.connect(self._edit_dlg)
            it.setSizeHint(w.sizeHint())
            self.left_list.addItem(it)
            self.left_list.setItemWidget(it, w)
        self._update_right_panel()

    def _on_left_click(self, item: QListWidgetItem) -> None:
        row = self.left_list.row(item)
        if 0 <= row < len(self.model.records):
            self._selected_id = self.model.records[row]["id"]
        self._update_right_panel()

    def _update_right_panel(self) -> None:
        rec = next((r for r in self.model.records if r["id"] == self._selected_id), None)
        if rec:
            for f in ["Tên", "Loại", "Số tiền", "Lãi suất (%)", "Kỳ hạn (tháng)",
                      "% trả góp", "Ngày đáo hạn", "Ghi chú"]:
                val = rec.get(f.lower().replace(" ", "_"), "")
                if f == "Số tiền":
                    val = f"{rec['amount']:,.0f} ₫"
                self._detail_labels[f].setText(str(val))
        else:
            for lbl in self._detail_labels.values():
                lbl.setText("–")
        self._plot_cash_flow()

    def _plot_cash_flow(self) -> None:
        chart = QChart()
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundVisible(False)
        chart.setTitle("📈 Dòng tiền trả nợ theo thời gian")
        chart.setTitleBrush(QBrush(Qt.GlobalColor.white))

        rec = next((r for r in self.model.records if r["id"] == self._selected_id), None)
        if not rec:
            self.chart_view.setChart(chart)
            return

        amt = rec["amount"]
        rate = rec.get("rate", 0) / 100 / 12
        term = rec.get("term_months", 1)
        pay_pct = rec.get("pay_percent", 100)
        monthly = amt * rate + amt * (pay_pct / 100) / term

        series = QLineSeries()
        series.setName("Số tiền phải trả")
        pen = QPen(QColor("#3498db"))
        pen.setWidth(3)
        series.setPen(pen)

        balance = amt
        for m in range(term):
            interest = balance * rate
            principal = monthly - interest
            balance -= principal
            series.append(m + 1, monthly)

        def tip(point: QPointF, state: bool) -> None:
            if state:
                k = int(point.x())
                bal = amt - (monthly - amt * rate) * k
                QToolTip.showText(
                    QCursor.pos(),
                    f"Kỳ {k}\nSố trả: {monthly:,.0f} ₫\nDư nợ: {bal:,.0f} ₫"
                )

        series.hovered.connect(tip)
        chart.addSeries(series)

        axis_x = QValueAxis()
        axis_x.setRange(1, term)
        axis_x.setLabelFormat("%d")
        axis_x.setTitleText("Kỳ")
        axis_x.setLabelsColor(Qt.GlobalColor.white)
        axis_x.setTitleBrush(QBrush(Qt.GlobalColor.white))

        axis_y = QValueAxis()
        axis_y.setLabelFormat("%.0f")
        axis_y.setTitleText("Tiền trả (₫)")
        axis_y.setLabelsColor(Qt.GlobalColor.white)
        axis_y.setTitleBrush(QBrush(Qt.GlobalColor.white))

        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_x)
        series.attachAxis(axis_y)

        self.chart_view.setChart(chart)

    def _build_empty_chart(self) -> QChartView:
        view = QChartView()
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        view.setStyleSheet("background:transparent;")
        return view
    # endregion

    # region Dialog
    def _add_dlg(self) -> None:
        d = QDialog(self)
        d.setWindowTitle("Thêm khoản vay – nợ có lãi")
        d.setMinimumWidth(480)
        d.setStyleSheet(BRIGHT_COMBO)
        lo = QFormLayout(d)

        name_e = QLineEdit()
        icon_c = QComboBox()
        icon_c.addItems(["📄", "🏠", "🚗", "💻", "📱", "✈️", "🎓", "💍", "🛍️", "🎯"])
        icon_c.setEditable(True)  # user gõ thêm icon
        typ_c = QComboBox()
        typ_c.addItems(["vay", "cho"])
        amt_e = QLineEdit()
        rate_e = QLineEdit("10")
        term_e = QLineEdit("12")
        pay_e = QLineEdit("100")
        due_e = QDateEdit()
        due_e.setCalendarPopup(True)
        due_e.setDate(QDate.currentDate())
        due_e.setDisplayFormat("dd/MM/yyyy")
        note_e = QLineEdit()

        widgets = [("Tên", name_e), ("Biểu tượng", icon_c), ("Loại", typ_c),
                   ("Số tiền", amt_e), ("Lãi suất (%)", rate_e),
                   ("Kỳ hạn (tháng)", term_e), ("% trả góp", pay_e),
                   ("Ngày đáo hạn", due_e), ("Ghi chú", note_e)]
        for lbl, w in widgets:
            lo.addRow(f"{lbl}:", w)

        btn_lo = QHBoxLayout()
        save = ModernButton("💾 Tính & Lưu", "#2ECC71")
        cancel = ModernButton("❌ Hủy", "#E74C3C")

        def save_record():
            try:
                rec = {
                    "name": name_e.text().strip(),
                    "icon": icon_c.currentText().strip(),
                    "type": typ_c.currentText(),
                    "amount": int(amt_e.text() or 0),
                    "rate": float(rate_e.text() or 0),
                    "term_months": int(term_e.text() or 1),
                    "pay_percent": float(pay_e.text() or 100),
                    "due": due_e.date().toString("dd/MM/yyyy"),
                    "note": note_e.text().strip(),
                    "paid_pct": 0
                }
                self.model.add(rec)
                d.accept()
                self._refresh()
            except ValueError:
                from PyQt6.QtWidgets import QMessageBox
                QMessageBox.warning(d, "Lỗi", "Vui lòng kiểm tra lại các ô số!")

        save.clicked.connect(save_record)
        cancel.clicked.connect(d.reject)
        btn_lo.addWidget(save)
        btn_lo.addWidget(cancel)
        lo.addRow(btn_lo)

        d.exec()

    def _edit_dlg(self, _id: int) -> None:
        rec = next((r for r in self.model.records if r["id"] == _id), None)
        if not rec:
            return
        d = QDialog(self)
        d.setWindowTitle("Sửa khoản vay")
        d.setMinimumWidth(480)
        d.setStyleSheet(BRIGHT_COMBO)
        lo = QFormLayout(d)

        name_e = QLineEdit(rec["name"])
        icon_c = QComboBox()
        icon_c.addItems(["📄", "🏠", "🚗", "💻", "📱", "✈️", "🎓", "💍", "🛍️", "🎯"])
        icon_c.setCurrentText(rec.get("icon", "📄"))
        icon_c.setEditable(True)
        typ_c = QComboBox()
        typ_c.addItems(["vay", "cho"])
        typ_c.setCurrentText(rec["type"])
        amt_e = QLineEdit(str(rec["amount"]))
        rate_e = QLineEdit(str(rec.get("rate", 0)))
        term_e = QLineEdit(str(rec.get("term_months", 1)))
        pay_e = QLineEdit(str(rec.get("pay_percent", 100)))
        due_e = QDateEdit()
        due_e.setCalendarPopup(True)
        due_e.setDate(QDate.fromString(rec.get("due", ""), "dd/MM/yyyy"))
        due_e.setDisplayFormat("dd/MM/yyyy")
        note_e = QLineEdit(rec.get("note", ""))

        widgets = [("Tên", name_e), ("Biểu tượng", icon_c), ("Loại", typ_c),
                   ("Số tiền", amt_e), ("Lãi suất (%)", rate_e),
                   ("Kỳ hạn (tháng)", term_e), ("% trả góp", pay_e),
                   ("Ngày đáo hạn", due_e), ("Ghi chú", note_e)]
        for lbl, w in widgets:
            lo.addRow(f"{lbl}:", w)

        btn_lo = QHBoxLayout()
        save = ModernButton("💾 Lưu", "#2ECC71")
        cancel = ModernButton("❌ Hủy", "#E74C3C")

        def save():
            try:
                self.model.update(_id,
                                  name=name_e.text().strip(),
                                  icon=icon_c.currentText().strip(),
                                  type=typ_c.currentText(),
                                  amount=int(amt_e.text() or 0),
                                  rate=float(rate_e.text() or 0),
                                  term_months=int(term_e.text() or 1),
                                  pay_percent=float(pay_e.text() or 100),
                                  due=due_e.date().toString("dd/MM/yyyy"),
                                  note=note_e.text().strip())
                d.accept()
                self._refresh()
            except ValueError:
                from PyQt6.QtWidgets import QMessageBox
                QMessageBox.warning(d, "Lỗi", "Vui lòng kiểm tra lại các ô số!")

        save.clicked.connect(save)
        cancel.clicked.connect(d.reject)
        btn_lo.addWidget(save)
        btn_lo.addWidget(cancel)
        lo.addRow(btn_lo)

        d.exec()
    # endregion

class MemberNode(QGraphicsItem):
    def __init__(self, name: str, data: FinanceData, icon: str = "👤") -> None:
        super().__init__()
        self.name = name
        self.icon = icon
        self.data = data
        self.transactions: list[dict] = []  # [{"date": str, "cat": str, "amt": int, "note": str}]
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)
        self.setAcceptHoverEvents(True)
        self.w, self.h = 220, 160  # tăng để hiển thị nhiều hơn

    def boundingRect(self) -> QRectF:
        return QRectF(0, 0, self.w, self.h)

    def paint(self, painter: QPainter, option, widget) -> None:  # type: ignore
        painter.setBrush(QBrush(QColor("#302b63")))
        painter.setPen(QPen(Qt.GlobalColor.white, 2))
        painter.drawRoundedRect(self.boundingRect(), 10, 10)

        # Header
        painter.drawText(QRectF(0, 5, self.w, 30), Qt.AlignmentFlag.AlignCenter, self.icon)
        painter.drawText(QRectF(0, 30, self.w, 25), Qt.AlignmentFlag.AlignCenter, self.name)

        # Nhóm theo ngày
        from collections import defaultdict
        daily = defaultdict(list)
        for tx in self.transactions:
            daily[tx["date"]].append(tx)

        y_offset = 60
        max_lines = 4  # giới hạn hiển thị
        lines = 0
        for d, txs in sorted(daily.items(), reverse=True):
            if lines >= max_lines:
                break
            total = sum(t["amt"] for t in txs)
            painter.drawText(QRectF(5, y_offset, self.w - 10, 20), Qt.AlignmentFlag.AlignLeft, f"{d}: {total:+,.0f}đ")
            y_offset += 20
            for tx in txs[:2]:  # tối đa 2 dòng mỗi ngày
                if lines >= max_lines:
                    break
                icon = tx["cat"].split()[0]
                painter.drawText(QRectF(10, y_offset, self.w - 20, 18), Qt.AlignmentFlag.AlignLeft, f"  {icon} {tx['amt']:+,.0f}đ – {tx['note'][:15]}")
                y_offset += 18
                lines += 1
            if len(txs) > 2:
                painter.drawText(QRectF(10, y_offset, self.w - 20, 18), Qt.AlignmentFlag.AlignLeft, f"  ... và {len(txs)-2} mục nữa")
                y_offset += 18
                lines += 1

        if not daily:
            painter.drawText(QRectF(0, 80, self.w, 30), Qt.AlignmentFlag.AlignCenter, "Chưa có chi tiêu")

    def mouseDoubleClickEvent(self, event) -> None:  # type: ignore
        dlg = MemberDetailDialog(self, self.data)
        dlg.exec()
        self.update()

    def contextMenuEvent(self, event) -> None:  # type: ignore
        menu = QMenu()
        menu.setStyleSheet(CONTEXT_STYLE)
        act = menu.addAction("❌ Xóa thành viên")
        if menu.exec(event.screenPos()):
            self.scene().removeItem(self)

class MemberDetailDialog(QDialog):
    def __init__(self, node: MemberNode, data: FinanceData) -> None:
        super().__init__()
        self.node = node
        self.data = data
        self.setWindowTitle(f"Chi tiêu của {node.name}")
        self.setMinimumWidth(500)
        self.setStyleSheet(BRIGHT_COMBO)
        self.init_ui()

    def init_ui(self) -> None:
        lo = QVBoxLayout()

        # Bảng chi tiêu
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Ngày", "Danh mục", "Số tiền", "Ghi chú", "Xóa"])
        self.table.setStyleSheet(TX_LIST_STYLE)
        self.table.horizontalHeader().setStretchLastSection(True)
        lo.addWidget(self.table)

        # Nút thêm
        add_btn = ModernButton("➕ Thêm chi tiêu", "#2ECC71")
        add_btn.clicked.connect(self._add_tx_dlg)
        lo.addWidget(add_btn)

        self.setLayout(lo)
        self._load_table()

    def _load_table(self) -> None:
        self.table.setRowCount(0)
        for tx in self.node.transactions:
            self._add_row(tx)

    def _add_row(self, tx: dict) -> None:
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(tx["date"]))
        self.table.setItem(row, 1, QTableWidgetItem(tx["cat"]))
        amt = QLabel(f'{tx["amt"]:+,.0f}đ')
        amt.setStyleSheet("color:#2ECC71;" if tx["amt"] > 0 else "color:#E74C3C;")
        self.table.setCellWidget(row, 2, amt)
        self.table.setItem(row, 3, QTableWidgetItem(tx["note"]))
        del_btn = QPushButton("❌")
        del_btn.setFixedSize(30, 30)
        del_btn.clicked.connect(lambda: (self.node.transactions.remove(tx), self._load_table()))
        self.table.setCellWidget(row, 4, del_btn)

    def _add_tx_dlg(self) -> None:
        d = QDialog(self)
        d.setWindowTitle("Thêm chi tiêu")
        d.setMinimumWidth(400)
        d.setStyleSheet(BRIGHT_COMBO)
        lo = QVBoxLayout()
        date_e = QLineEdit(datetime.now().strftime("%d/%m/%Y"))
        cat_c = QComboBox()
        cat_c.addItems([k for k in self.data.categories.keys() if k != '💰 Thu nhập'])
        amt_e = QLineEdit()
        note_e = QLineEdit()
        for w, lbl in zip([date_e, cat_c, amt_e, note_e], ["📅 Ngày", "📂 Danh mục", "💰 Số tiền", "📝 Ghi chú"]):
            lo.addWidget(QLabel(lbl))
            lo.addWidget(w)
        btn = QHBoxLayout()
        save = ModernButton("💾 Lưu", "#2ECC71")
        cancel = ModernButton("❌ Hủy", "#E74C3C")
        save.clicked.connect(lambda: (self.node.transactions.append({"date": date_e.text(), "cat": cat_c.currentText(), "amt": int(amt_e.text() or 0), "note": note_e.text()}), d.accept(), self._load_table()))
        cancel.clicked.connect(d.reject)
        btn.addWidget(save)
        btn.addWidget(cancel)
        lo.addLayout(btn)
        d.setLayout(lo)
        d.exec()


class FamilyTab(QWidget):
    def __init__(self, data: FinanceData) -> None:
        super().__init__()
        self.data = data
        self.init_ui()

    def init_ui(self) -> None:
        lo = QVBoxLayout()
        lo.addWidget(QLabel("👨‍👩‍👧 Mô hình chi tiêu gia đình"))

        self.view = QGraphicsView()
        self.scene = QGraphicsScene()
        self.view.setScene(self.scene)
        self.view.setStyleSheet("background:#1a1a2e;border:none;")
        lo.addWidget(self.view)

        add = ModernButton("➕ Thành viên", "#3498db")
        add.clicked.connect(self._add_member)
        lo.addWidget(add)
        self.setLayout(lo)

        # mẫu sẵn
        self.scene.addItem(MemberNode("Bố", self.data, "👨"))
        self.scene.addItem(MemberNode("Mẹ", self.data, "👩"))
        self.scene.addItem(MemberNode("Con", self.data, "🧒"))

    def _add_member(self) -> None:
        name, ok = QInputDialog.getText(self, "Thêm thành viên", "Tên:")
        if ok and name:
            self.scene.addItem(MemberNode(name, self.data, "👤"))




# ----------------------------------------------
#  FinanceManager – full visual-finance edition
# ----------------------------------------------
class FinanceManager(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.data = FinanceData()
        self.init_ui()

    def init_ui(self) -> None:
        self.setWindowTitle("💰 Finance Manager Pro")
        self.setGeometry(100, 100, 1400, 800)

                # ----- MAIN GRADIENT -----
        self.setStyleSheet(MAIN_WINDOW_STYLE)

        # ----- CENTRAL -----
        cw = QWidget()
        self.setCentralWidget(cw)
        main = QVBoxLayout()
        main.setContentsMargins(20, 20, 20, 20)

        # ----- HEADER (glass) -----
        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet("""
            QFrame{
                background: rgba(255,255,255,0.10);
                border-radius: 15px;
                border: 1px solid rgba(255,255,255,0.2);
            }
        """)
        glass = QGraphicsDropShadowEffect()
        glass.setBlurRadius(25)
        glass.setColor(QColor(52, 152, 219, 200))
        glass.setOffset(0, 3)
        header.setGraphicsEffect(glass)

        hbox = QHBoxLayout(header)
        hbox.setContentsMargins(20, 0, 20, 0)

        title = QLabel("💰 Finance Manager")
        title.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        hbox.addWidget(title)
        hbox.addStretch()

        user_btn = QPushButton("🐧GM FINN 🐧▾")
        user_btn.setFixedHeight(42)
        user_btn.setStyleSheet("""
            QPushButton{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                            stop:0 rgba(255,255,255,0.25),
                                            stop:1 rgba(255,255,255,0.1));
                border: 1px solid rgba(255,255,255,0.3);
                border-radius: 20px;
                color: white;
                padding: 0 18px;
                font-weight: bold;
            }
            QPushButton:hover{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                            stop:0 rgba(255,255,255,0.35),
                                            stop:1 rgba(255,255,255,0.15));
                border: 1px solid #3498db;
            }
            QPushButton:pressed{
                background: rgba(255,255,255,0.1);
            }
        """)
        menu = QMenu(user_btn)
        menu.setStyleSheet(CONTEXT_STYLE)
        for txt in ["🥰 Hồ sơ", "🔐 Đổi mật khẩu", "🚪 Đăng xuất"]:
            menu.addAction(txt)
        user_btn.setMenu(menu)
        hbox.addWidget(user_btn)

        main.addWidget(header)

        # ----- TABS -----
        self.tabs = QTabWidget()
        self.tabs.addTab(DashboardTab(self.data), "📊 Dashboard")
        self.tabs.addTab(TransactionTab(self.data), "💳 Giao dịch")
        self.tabs.addTab(BudgetTab(self.data), "🎯 Ngân sách")
        self.tabs.addTab(DebtTab(self.data), "💰 Vay nợ")
        self.tabs.addTab(FamilyTab(self.data), "👨‍👩‍👧 Gia đình")
        self.tabs.addTab(QWidget(), "🔔 Thông báo")
        self.tabs.addTab(QWidget(), "⚙️ Cài đặt")

        main.addWidget(self.tabs)
        cw.setLayout(main)

        # ----- CONTEXT MENU -----
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_context)

    def _show_context(self, pos: QPoint) -> None:
        m = QMenu(self)
        m.setStyleSheet(CONTEXT_STYLE)
        m.addAction("🔄 Làm mới")
        m.addAction("💾 Sao lưu")
        m.addAction("⚙️ Cài đặt", lambda: self.tabs.setCurrentIndex(6))
        m.exec(self.mapToGlobal(pos))

# ---------------- RUN ----------------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    win = FinanceManager()
    win.show()
    sys.exit(app.exec())