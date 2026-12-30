# Stereo endoscope objective, 11 elements, focus from 3.2 to 33 mm

- lens: US11058287B2/example-3
- source: US11058287B2
- example: Example 3, table 3 in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope by Olympus, one of a pair of equal ones. Moving
lenses change the focus, and with it the angle between the two views.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d4 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | 3.2 | 1.79 | 1.03 | 1.87 | 0.33 |
| 2 | 33 | 0.15 | 2.66 | 0.24 | 1.96 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88300 / 40.77 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.49 | 1.88300 / 40.77 |  |
| 4 | 1.493 | d4 | air | asphere |
| 5 | -2.666 | 0.41 | 1.88300 / 40.77 | asphere |
| 6 | 1.955 | 1.09 | 1.67790 / 55.34 |  |
| 7 | -2.556 | 0.1 | air |  |
| 8 | -7.623 | 0.81 | 1.67790 / 55.34 |  |
| 9 | -3.129 | 0.08 | air |  |
| 10 | 9.042 | 0.9 | 1.65160 / 58.55 |  |
| 11 | -3.948 | 0.08 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 2.502 | 0.41 | 1.77250 / 49.60 |  |
| 14 | 1.449 | d14 | air |  |
| 15 | 4.887 | 0.7 | 1.88300 / 40.77 | asphere |
| 16 | 10.269 | 0.13 | air | asphere |
| 17 | 6.686 | 0.9 | 1.72916 / 54.68 |  |
| 18 | -3.258 | 0.41 | 1.92286 / 18.90 |  |
| 19 | 4.438 | 0.13 | air |  |
| 20 | 3.937 | 1.13 | 1.88300 / 40.77 | asphere |
| 21 | -7.381 | 0.1 | air |  |
| 22 | -7.654 | 0.81 | 1.88300 / 40.77 |  |
| 23 | -4.593 | 0.12 | air | asphere |
| 24 | infinity | 1 | 1.51009 / 63.64 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0.516 | 0 | 0 |
| 5 | 0 | -2.19676E-02 | -3.88873E-03 |
| 15 | 0 | -5.78515E-03 | 0 |
| 16 | 0 | -2.89686E-02 | 0 |
| 20 | 0 | -1.55362E-02 | -5.29948E-03 |
| 23 | 0 | -1.22317E-02 | -1.36559E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- No focal length, F-number or field is printed. The image falls on the printed plane at both object
  distances. The table of the conditions at the end has ratios of group focal lengths: see
  [text.md](../text.md).

## Notes

- The table is for one of the two channels, left and right, that give the depth in the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
