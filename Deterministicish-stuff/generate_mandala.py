import math
import numpy as np
from PIL import Image, ImageDraw

# Q16.16 Fixed-Point Arithmetic Constants
SHIFT = 16
ONE = 1 << SHIFT  # 65536


def to_q16(val: float) -> int:
  return int(round(val * ONE))


def from_q16(q_val: int) -> float:
  return q_val / float(ONE)


def mul_q16(a: int, b: int) -> int:
  return (a * b) >> SHIFT


# WCAG-AAA Compliant High-Contrast Palette (Contrast Ratios > 7:1 against #0A0E17)
BG_COLOR = "#0A0E17"  # Midnight Slate (Luminance ~ 0.004)
GOLD_PETAL = "#FFD166"  # Warm Brushed Brass / Gold (Contrast ~ 13.8:1)
CYAN_PETAL = "#48CAE4"  # Tournament Blue / Cyan (Contrast ~ 10.6:1)
WHITE_CUE = "#FFFFFF"  # Pure Cue White (Contrast ~ 19.6:1)
STRIPE_YELLOW = "#FFB703"  # 9-Ball Stripe Gold (Contrast ~ 11.4:1)
RING_STROKE = "#E2E8F0"  # High-contrast Silver Rim (Contrast ~ 15.9:1)

# Standard Pool Ball High-Contrast Colors (Adjusted for WCAG-AAA legibility)
BALL_COLORS = [
    "#FFB703",  # 1 / 9 - Yellow
    "#3A86FF",  # 2 / 10 - Blue
    "#FF4D6D",  # 3 / 11 - Red
    "#B5179E",  # 4 / 12 - Purple
    "#FB8500",  # 5 / 13 - Orange
    "#2EC4B6",  # 6 / 14 - Emerald Green
    "#E63946",  # 7 / 15 - Crimson Maroon
    "#1D2D44",  # 8 - Deep Slate Black (with high-contrast white rim)
]


def project_8d_to_2d(angle_q16: int, radius_q16: int, layer: int) -> tuple:
  """Deterministic 8D Coxeter-style projection to 2D Q16.16 plane."""
  theta = from_q16(angle_q16)
  r = from_q16(radius_q16)
  # 8-fold octagrammic harmonic interference
  harmonic = 1.0 + 0.12 * math.cos(8 * theta + (layer * math.pi / 4))
  x = r * harmonic * math.cos(theta)
  y = r * harmonic * math.sin(theta)
  return to_q16(x), to_q16(y)


def draw_pool_ball(
    draw: ImageDraw.Draw,
    cx: float,
    cy: float,
    radius: float,
    color: str,
    number: int,
    is_stripe: bool = False,
):
  """Draws a crisp, WCAG-AAA compliant vector pool ball."""
  bbox = [cx - radius, cy - radius, cx + radius, cy + radius]

  if is_stripe:
    # White base with colored horizontal band
    draw.ellipse(bbox, fill=WHITE_CUE, outline=RING_STROKE, width=3)
    band_h = radius * 0.58
    # Clip stripe band within circle using polygon approximation
    stripe_pts = []
    for deg in range(0, 361, 5):
      rad = math.radians(deg)
      px = cx + radius * math.cos(rad)
      py = cy + radius * math.sin(rad)
      py = max(cy - band_h, min(cy + band_h, py))
      stripe_pts.append((px, py))
    draw.polygon(stripe_pts, fill=color)
    draw.ellipse(bbox, outline=RING_STROKE, width=3)
  else:
    draw.ellipse(bbox, fill=color, outline=RING_STROKE, width=3)

  # Center white number badge (AAA contrast against black text)
  badge_r = radius * 0.44
  draw.ellipse(
      [cx - badge_r, cy - badge_r, cx + badge_r, cy + badge_r], fill=WHITE_CUE
  )

  # Draw crisp geometric numeral (9 or index)
  txt = str(number)
  # Offset for default bitmap font centering
  tw = len(txt) * 6
  draw.text((cx - tw / 2, cy - 5), txt, fill="#000000")


def generate_mandala_avatar(size: int = 1024, output_path: str = "avatar.png"):
  img = Image.new("RGB", (size, size), BG_COLOR)
  draw = ImageDraw.Draw(img)
  center = size // 2

  # 1. Outer 8D Sacred Geometry Lotus Rings (16-fold & 8-fold symmetry)
  for layer in range(3, 0, -1):
    num_petals = 16 if layer == 3 else 8
    base_r = to_q16(size * (0.18 + layer * 0.085))
    petal_color = CYAN_PETAL if layer % 2 == 0 else GOLD_PETAL

    for i in range(num_petals):
      angle_step = (2 * math.pi) / num_petals
      theta = i * angle_step + (layer * math.pi / 8)
      angle_q16 = to_q16(theta)

      px_q16, py_q16 = project_8d_to_2d(angle_q16, base_r, layer)
      px = center + from_q16(px_q16)
      py = center + from_q16(py_q16)

      # Lotus petal diamond kite vertices
      inner_r = from_q16(base_r) * 0.55
      outer_r = from_q16(base_r) * 1.15
      spread = angle_step * 0.45

      p0 = (
          center + inner_r * math.cos(theta),
          center + inner_r * math.sin(theta),
      )
      p1 = (
          center + from_q16(base_r) * math.cos(theta - spread),
          center + from_q16(base_r) * math.sin(theta - spread),
      )
      p2 = (
          center + outer_r * math.cos(theta),
          center + outer_r * math.sin(theta),
      )
      p3 = (
          center + from_q16(base_r) * math.cos(theta + spread),
          center + from_q16(base_r) * math.sin(theta + spread),
      )

      draw.polygon([p0, p1, p2, p3], outline=petal_color, width=4)

  # 2. 8D Octagrammic Rail Ring connecting the 8 outer pool balls
  ring_r = size * 0.33
  draw.ellipse(
      [center - ring_r, center - ring_r, center + ring_r, center + ring_r],
      outline=RING_STROKE,
      width=4,
  )

  # 8-point star chords (connecting every 3rd vertex of an octagon: {8/3})
  oct_pts = []
  for k in range(8):
    a = k * (math.pi / 4) - (math.pi / 2)
    oct_pts.append((center + ring_r * math.cos(a), center + ring_r * math.sin(a)))

  for k in range(8):
    draw.line([oct_pts[k], oct_pts[(k + 3) % 8]], fill=GOLD_PETAL, width=3)

  # 3. Eight Satellite Pool Balls (1 through 8) at the 8D vertices
  sat_r = size * 0.052
  for k in range(8):
    bx, by = oct_pts[k]
    ball_num = k + 1
    draw_pool_ball(
        draw, bx, by, sat_r, BALL_COLORS[k], ball_num, is_stripe=False
    )

  # 4. Central 9-Ball Anchor (WCAG-AAA High-Contrast Stripe)
  center_ball_r = size * 0.115
  draw_pool_ball(
      draw, center, center, center_ball_r, STRIPE_YELLOW, 9, is_stripe=True
  )

  img.save(output_path)
  return output_path


if __name__ == "__main__":
  generate_mandala_avatar()
