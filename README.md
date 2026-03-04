# QPySR — 量子力學算符方程的符號回歸求解器

基於 [PySR](https://github.com/MilesCranmer/PySR) 擴展，用於從數值數據中發現或擬合**量子力學算符方程**的符號表達式（Symbolic Regression for quantum operator equations）。

---

## 功能

| 功能項 | 說明 |
|--------|------|
| **核心** | 使用 PySR 並在其上擴展，實現「量子力學算符方程」的符號回歸求解。 |
| **算符處理** | PySR 本質處理標量；量子力學的微分算符（如 \(-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}\)）透過**特徵工程**事先算好（如 \(\psi''\)）當成輸入，讓 PySR 學習 \(H\psi = E\psi\) 的組合關係。 |
| **非交換性** | 預設不實現算符非交換；必要時可透過自訂運算或約束限制搜尋空間。 |
| **物理約束** | 支援複雜度懲罰、Pareto 前緣、可選的維度分析；可自訂 loss 以滿足 \(H\psi = E\psi\) 等物理自洽。 |
| **典型應用** | 從 \(\psi, \psi'', V\) 發現能量 \(E\)；從 \(\psi, \psi''\) 反推位能 \(V(x)\)；雙井、含時、多體等進階案例。 |

本專案提供：

- **資料層**：產生 \(\psi(x)、\psi''(x)、V(x)\) 等 QM 特徵。
- **求解層**：封裝 PySR，預設 QM 友善的運算元與變數名。
- **最簡單範例**：一維量子諧振子（QHO）中，從 \(\psi,\psi'',V\) 擬合出常數 \(E\)（即發現 \(H\psi = E\psi\) 的本徵值）。

---

## 安裝

```bash
pip install -r requirements.txt
```

PySR 依賴 Julia。若未安裝 Julia，請先安裝 [Julia](https://julialang.org/) 並確保 `julia` 在 PATH 中；首次執行 PySR 時會自動安裝 SymbolicRegression.jl。

---

## 最簡單求解範例：QHO 發現能量 E

一維量子諧振子 \(H\psi = \bigl(-\frac{1}{2}\frac{d^2}{dx^2} + \frac{1}{2}x^2\bigr)\psi = E\psi\)（\(\hbar=m=\omega=1\)），基態 \(E=0.5\)。  
我們給 PySR 輸入 \(\psi,\, \psi''\,, V\)，讓它擬合出目標 \(y = E\)（常數）。

```bash
python examples/simple_qho_discover_E.py
```

或於 Python 中：

```python
from qpysr import make_qho_data, QMSymbolicRegressor

# 產生 QHO 基態數據 (x, psi, psi'', V)，目標 y = E = 0.5
X, y = make_qho_data(n_points=300)

# 建立並擬合 QM 符號回歸模型
model = QMSymbolicRegressor(niterations=40)
model.fit(X, y)

print("Discovered E:", model.sympy())
```

輸出應接近常數 `0.5`（或含小數的等效式），對應 \(H\psi = E\psi\) 中的 \(E\)。

---

## 專案結構

```
QPySR/
├── README.md
├── requirements.txt
├── qpysr/
│   ├── __init__.py
│   ├── data.py      # QM 數據生成 (ψ, ψ'', V, 網格)
│   └── solver.py    # 基於 PySR 的 QM 符號回歸求解器
├── examples/
│   └── simple_qho_discover_E.py   # 最簡單範例：QHO 發現 E
```

---

## 進階

- **反推位能**：給定 \(\psi, \psi''\) 與 \(E\)，擬合 \(V(x)\)（見對話中的 sech 位能、雙井等）。
- **Pareto 分析**：用 `model.get_hof()` 畫複雜度–誤差圖並選拐點公式。
- **維度分析**：在 `QMSymbolicRegressor` 中傳入 `variable_units` / `y_units`（若 PySR 支援）。
