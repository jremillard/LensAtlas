# Telephoto lens with a diffractive surface, 295.63 mm, f/2.91

- lens: US8654456B2/example-7
- source: US8654456B2
- example: Numerical Example 7, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.63
- f_number: 2.91
- half_field_deg: 4.19
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.224 | 16.37 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 539.442 | 3 | 1.48749 / 70.2 | diffractive, element 2 |
| 3 | 1510.42 | 61.14 | air |  |
| 4 | 79.429 | 11.97 | 1.48749 / 70.2 | element 3, asphere |
| 5 | -140.753 | 2.8 | 2.00330 / 28.3 | element 4 |
| 6 | -962.892 | 9.62 | air |  |
| 7 | 2775.681 | 2.1 | 1.61405 / 55.0 | element 5 |
| 8 | 60.306 | 34.47 | air |  |
| 9 | infinity | 8.51 | air | stop |
| 10 | 106.493 | 1.8 | 1.80809 / 22.8 | element 6 |
| 11 | 43.439 | 7.06 | 1.72916 / 54.7 | element 7 |
| 12 | -200.4 | 0.95 | air |  |
| 13 | 121.737 | 4.25 | 1.84666 / 23.8 | element 8 |
| 14 | -107.314 | 1.65 | 1.59282 / 68.6 | element 9 |
| 15 | 38.403 | 5.01 | air |  |
| 16 | -89.761 | 1.6 | 1.83481 / 42.7 | element 10 |
| 17 | 62.487 | 2.82 | air |  |
| 18 | infinity | 0 | air |  |
| 19 | 92.835 | 9.3 | 1.61340 / 44.3 | element 11 |
| 20 | -34.92 | 2 | 1.59282 / 68.6 | element 12 |
| 21 | -191.348 | 5.03 | air |  |
| 22 | 57.939 | 6.52 | 1.48749 / 70.2 | element 13 |
| 23 | 1287.265 | 8 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 56.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.614463 | 8.54185E-08 | 4.32621E-12 | -6.67336E-16 | 1.36227E-18 | -4.55872E-22 | 5.37448E-26 |
| 4 | 3.51567 | -1.11556E-06 | -4.53864E-10 | -2.42878E-14 | -5.86338E-16 | 6.00795E-19 | -3.704E-22 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -4.00052E-05 | 2.98192E-09 | -1.82246E-12 | 7.12777E-16 | -9.91647E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.63 | mm | 1.18 | printed | lens table of Numerical Example 7 |
| bf | paraxial image distance from the last surface |  | 56.02 | mm | 0.224 | printed | Numerical Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
