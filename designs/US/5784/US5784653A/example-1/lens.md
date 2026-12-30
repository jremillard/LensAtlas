# Compact camera zoom 39 to 102 mm, F/3.9 to F/10

- lens: US5784653A/example-1
- source: US5784653A
- example: TABLE 1 and TABLE 2
- type: photographic zoom
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of two groups for a compact film camera: a front group of five lenses that focuses the
light and a rear group of two lenses that spreads it. Zooming moves both groups. By Asahi Kogaku
(Pentax), from a patent on an electronically controlled camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Aperture: see the table. The F-number is printed for the first and last position.
- Half field: see the table. It is printed for the first and last position.
- Image plane at the printed distance, the last thickness.

| position | d9 | d13 | F-number | half field (deg) |
|---|---|---|---|---|
| 1 | 12.56 | 9.46 | 3.9 | 28.4 |
| 2 | 10.44 | 14.49 |  |  |
| 3 | 5.42 | 35.81 |  |  |
| 4 | 3.05 | 57.08 |  |  |
| 5 | 2.59 | 63.09 | 10 | 12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.55 | 2.1 | 1.48749 / 70.2 |  |
| 2 | 42.627 | 1.65 | air |  |
| 3 | -15.428 | 1.66 | 1.83400 / 37.2 |  |
| 4 | -30.458 | 3.06 | air |  |
| 5 | 631.122 | 2.8 | 1.51633 / 64.1 |  |
| 6 | -16.98 | 0.1 | air |  |
| 7 | 91.952 | 3.42 | 1.53996 / 59.5 |  |
| 8 | -11.244 | 1.6 | 1.80400 / 46.6 |  |
| 9 | -23.784 | d9 | air |  |
| 10 | -42.469 | 2.5 | 1.58547 / 29.9 | asphere |
| 11 | -26.49 | 5.04 | air |  |
| 12 | -10.416 | 1.5 | 1.71299 / 53.9 |  |
| 13 | -48.829 | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.96223E-05 | 2.52645E-07 | 2.89629E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.4 | printed | TABLE 2 |
| f_2 | focal length | position 2 | 45 | mm | 0.5 | printed | TABLE 2 |
| f_3 | focal length | position 3 | 70 | mm | 0.5 | printed | TABLE 2 |
| f_4 | focal length | position 4 | 95 | mm | 0.5 | printed | TABLE 2 |
| f_5 | focal length | position 5 | 102 | mm | 0.5 | printed | TABLE 2 |
| bf_1 | back focus | position 1 | 9.47 | mm | 0.05 | printed | TABLE 1 |
| bf_5 | back focus | position 5 | 63.1 | mm | 0.3 | printed | TABLE 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness d13 is the printed total length TL minus the thicknesses and d9.
- The patent does not say where the stop is.
- The table was read by an AI from the text of the patent and traced before it was taken.
