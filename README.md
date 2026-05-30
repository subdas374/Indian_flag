# 🇮🇳 Coding Country Flags: India — Python Turtle

A beginner-friendly Python script that draws the **Indian National Flag** step-by-step using the built-in `turtle` graphics library. Great for learning loops, functions, and coordinate-based drawing.

---

## Preview

The script renders:
- 🟠 **Saffron** top band
- ⬜ **White** middle band
- 🟢 **India Green** bottom band
- 🔵 **Ashoka Chakra** — the navy blue wheel with 24 spokes at the centre

---

## Requirements

- Python **3.x** (turtle is part of the standard library — no extra installs needed)

---

## How to Run

```bash
python india_flag.py
```

> Click the window to close it after the drawing is complete.

---

## How It Works

### 1. Canvas Setup
A dark (`#1A1A1A`) background is used to make the flag colours pop visually.

### 2. Three Bands
A reusable `draw_rectangle()` helper draws each horizontal band:

| Band   | Colour       | Hex Code  |
|--------|--------------|-----------|
| Top    | Saffron      | `#FF9933` |
| Middle | White        | `#FFFFFF` |
| Bottom | India Green  | `#138808` |

### 3. Ashoka Chakra
The 24-spoked wheel is drawn at the centre of the white band:
- An outer **navy blue circle** (`#000080`) with radius 40
- A small **hub circle** at the centre
- **24 spokes** drawn by rotating 15° between each (`360° ÷ 24 = 15°`)

---

## Key Concepts Demonstrated

- **Functions** — `draw_rectangle()` to avoid repetitive code
- **For loops** — drawing the rectangle sides and all 24 spokes
- **Turtle movement** — `goto()`, `forward()`, `backward()`, `right()`
- **Fill & colour** — `begin_fill()`, `end_fill()`, `color()`
- **Coordinate system** — placing shapes precisely on the canvas

---

## Customisation Ideas

- Change `t.speed(4)` to `t.speed(1)` for a slower, more visible draw — or `0` for instant
- Adjust `flag_width` and `band_height` to resize the flag
- Add a flagpole using `t.goto()` and a vertical line

---

## License

Free to use and modify for educational purposes.
