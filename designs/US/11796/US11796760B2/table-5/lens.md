# Camera lens, 5 elements, 19 mm, f/3.27

- lens: US11796760B2/table-5
- source: US11796760B2
- example: Table 5, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- f_number: 3.27
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The focal length is 19 mm at f/3.27.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 5.5 | 1.723 / 29.5 |  |
| 3 | infinity | 5.5 | 1.723 / 29.5 |  |
| 4 | infinity | 3 | air |  |
| 5 | 4.61 | 2.218 | 1.534 / 55.7 | element 1, asphere |
| 6 | -10.08 | 0.113 | air | asphere |
| 7 | -9.3 | 0.3 | 1.615 / 26 | element 2, asphere |
| 8 | 4.79 | 0.89 | air | asphere |
| 9 | 7.54 | 1.067 | 1.671 / 19.2 | element 3, asphere |
| 10 | 74.15 | 0.1 | air | asphere |
| 11 | 5.45 | 1.071 | 1.615 / 26 | element 4, asphere |
| 12 | 3.82 | 2.815 | air | asphere |
| 13 | 4.62 | 0.506 | 1.534 / 55.7 | element 5, asphere |
| 14 | 4.65 | 5.563 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 3.148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.62152 | 0.00029 | 2e-05 |  |  |
| 6 | 0 | 0.00193 | 2e-05 | -2e-05 |  |
| 7 | 0 | 0.00094 | 0.0001 | -3e-05 |  |
| 8 | 0 | -0.00303 | 2e-05 |  |  |
| 9 | 0 | -0.00022 | -1e-05 | -2e-05 |  |
| 10 | 0 | -0.00252 | 2e-05 | -3e-05 |  |
| 11 | 0 | -0.00654 | -0.0003 | 4e-05 |  |
| 12 | 0 | -0.00401 | -0.00023 | 0.0001 | -1e-05 |
| 13 | 0 | -0.00697 | 0.00029 | 6e-05 |  |
| 14 | 0 | -0.00713 | 0.00029 | 4e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.076 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric terms are printed with five decimals, which is too coarse for the 8th and higher
  orders: real rays through the edge of the pupil do not focus.
