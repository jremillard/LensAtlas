# Zoom lens, 7 elements, 5.2 to 12.2 mm, f/2.75 to 4.1

- lens: US7295387B1/example-6
- source: US7295387B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 12.2
- f_number: 2.75 to 4.1
- half_field_deg: 30.9 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Lens optical system". It has 7
elements and 11 aspheric surfaces. The focal length is 5.2 to 12.2 mm at f/2.75 to 4.1, with a half
field of 30.9 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.75 | 30.9 | 0.3 | 12.8 | 6.53 |
| 2 | 12.2 | 3.5 | 14.2 | 2.8 | 5.1 | 10.3 |
| 3 | not given | 4.1 | 6 | 5.9 | 0.1 | 14.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.99 | 0.28 | 1.755 / 27.6 | element 1, asphere |
| 2 | 6.17 | 2.41 | 1.667 / 52.6 | element 2, asphere |
| 3 | 59.98 | d3 | air | asphere |
| 4 | 23.81 | 0.28 | 1.72 / 50.3 | element 3, asphere |
| 5 | 3.63 | 2.15 | air | asphere |
| 6 | 19.99 | 1.56 | 1.805 / 25.4 | element 4, asphere |
| 7 | -4.72 | 0.28 | 1.75 / 35.2 | element 5 |
| 8 | 12.5 | d8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.63 | 2.97 | 1.713 / 53.9 | element 6, asphere |
| 11 | -8.33 | 0.1 | air | asphere, diffractive |
| 12 | -6.42 | 1.34 | 1.805 / 25.4 | element 7, asphere |
| 13 | -27.54 | d13 | air | asphere |
| 14 | infinity | 3.4 | 1.517 / 64.1 |  |
| 15 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -0.000114 | 3.31e-06 | -1.21e-07 | 2.55e-09 |
| 2 | 0 | -0.000821 | 3.13e-05 | -1.58e-06 | 2.13e-08 |
| 3 | 0 | -5.33e-06 | -1.34e-07 | 6.52e-08 | -2.45e-10 |
| 4 | 0 | -0.00019 | 2.79e-06 | 1.01e-06 | -2.38e-08 |
| 5 | 0 | -0.00193 | -2.31e-05 | -3.04e-06 | -1.01e-07 |
| 6 | 0 | -0.00398 | 7.53e-05 | -2.21e-06 | -2.84e-08 |
| 8 | 0 | -0.0044 | 0.000148 | -5.67e-06 |  |
| 10 | 0 | -0.000781 | -5.46e-05 | -7.39e-06 | -4.74e-07 |
| 11 | 0 | -0.00199 | -0.000156 | -1.4e-05 | 7.32e-07 |
| 12 | 0 | 0.0081 | -0.00023 | 4e-06 |  |
| 13 | 0 | 0.00658 | 6.09e-05 | 1.33e-05 |  |

| surface | C2 | C4 |
|---|---|---|
| 11 | -0.00128 | 3.05e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12.2 | mm | 0.05 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Printed values that check_first_order.py does not find:** `f_1` and `f_2`. It leaves the power
  of the diffractive surface out (5.322 and 12.718 mm). With this power the focal lengths are 5.174
  and 12.243 mm; printed are 5.2 and 12.2.
- The diffractive surface has the phase 2π/λ0 · (C1 H² + C2 H⁴); C1 and C2 are the C2 and C4 of this
  file.
- The table is printed with few digits. At position 3 the calculated focal length is 30.4 mm, the
  printed one is 29.4 mm. Changes smaller than the rounding of the printed numbers bring all three
  focal lengths and the image distance to the printed values, so nothing is misprinted. The printed
  value of position 3 is left out here.
