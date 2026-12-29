# Projection television lens, 8 lenses, F/1.19, f = 123.672 mm

- lens: US5130850A/table-1
- source: US5130850A
- example: embodiment 1 (Table 1), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 123.672
- f_number: 1.19
- half_field_deg: 28.0
- magnification: -0.0986
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Eight
lenses. The glass lenses carry most of the power; two weak plastic lenses with aspheric surfaces
correct the picture, so warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1409.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.676 | 16.723 | 1.59162 / 61.3 |  |
| 2 | 714.714 | 1.178 | air |  |
| 3 | 135.366 | 6.886 | 1.49425 / 55.4 | asphere |
| 4 | 157.101 | 14.75 | air | asphere |
| 5 | 871.659 | 3.935 | 1.62442 / 36.3 |  |
| 6 | 111.14 | 25.758 | air |  |
| 7 | 96.04 | 29.792 | 1.59162 / 61.3 |  |
| 8 | -106.716 | 3.935 | 1.62443 / 36.3 |  |
| 9 | 446.034 | 9.322 | air |  |
| 10 | 160.126 | 16.723 | 1.59162 / 61.3 |  |
| 11 | -220.675 | 27.516 | air |  |
| 12 | -606.353 | 8.263 | 1.49425 / 55.4 | asphere |
| 13 | -224.811 | 19 | air | asphere |
| 14 | -63.298 | 3.45 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.1 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.68971 | 5.74158E-08 | 5.90563E-11 | 1.0864E-14 | -5.93097E-18 |
| 4 | 1.98054 | 2.81909E-07 | 9.24649E-11 | 2.25813E-14 | -7.29934E-18 |
| 12 | 44.5645 | -8.85467E-07 | -3.30435E-10 | 1.67375E-14 | -1.14804E-17 |
| 13 | -12.7959 | -7.28152E-07 | -3.43266E-10 | 3.40509E-14 | -9.39072E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.672 | mm | 1.4 | printed | embodiment 1 (Table 1) in text.md |
| magnification | magnification |  | -0.0986 |  | 0.000394 | printed | embodiment 1 (Table 1) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.44 | printed | embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (123.434 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.34 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
