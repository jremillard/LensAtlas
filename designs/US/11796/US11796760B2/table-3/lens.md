# Camera lens, 5 elements, 19 mm, f/2.35

- lens: US11796760B2/table-3
- source: US11796760B2
- example: Table 3, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19
- f_number: 2.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 19.1 mm.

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
| 1 | infinity | 6 | air |  |
| 2 | infinity | 6 | 1.723 / 29.5 |  |
| 3 | infinity | 4 | 1.723 / 29.5 |  |
| 4 | infinity | 2.35 | air |  |
| 5 | 4.96 | 2.341 | 1.534 / 55.7 | element 1, asphere |
| 6 | -15.58 | 0.1 | air | asphere |
| 7 | -94.88 | 0.888 | 1.639 / 23.5 | element 2, asphere |
| 8 | 4.14 | 1.242 | air | asphere |
| 9 | 3.95 | 0.961 | 1.671 / 19.2 | element 3, asphere |
| 10 | 33.13 | 0.1 | air | asphere |
| 11 | 13.7 | 0.5 | 1.639 / 23.5 | element 4, asphere |
| 12 | 3.01 | 1.228 | air | asphere |
| 13 | 6.25 | 0.899 | 1.544 / 56.1 | element 5, asphere |
| 14 | 10.61 | 8.353 | air | asphere |
| 15 | infinity | 0.21 | 1.519 / 64.2 |  |
| 16 | infinity | 1.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.65434 | 0.0003 |  |  |  |  |
| 6 | -1.10165 | 0.00071 | -2e-05 |  |  |  |
| 7 | -99 | -0.00144 | 0.00012 |  |  |  |
| 8 | 0.04811 | -0.00332 | 1e-05 | -1e-05 |  |  |
| 9 | 0.03444 | -0.00286 | 0.00019 | -1e-05 |  |  |
| 10 | 71.93392 | -0.00288 | 0.00032 | -2e-05 |  |  |
| 11 | -0.24152 | -0.00277 | -6e-05 | 4e-05 | -1e-05 |  |
| 12 | -0.0475 | -0.00558 | 0.00034 | 0.0001 | 2e-05 | -1e-05 |
| 13 | -1.13402 | -0.00556 | 0.0003 | 9e-05 | 1e-05 |  |
| 14 | -7.13739 | -0.00358 | -1e-05 | 4e-05 | 1e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19 | mm | 0.11 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.174 | mm | 0.38 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 19.1 mm and the patent prints 19. Real rays focus sharply at the
  printed image plane.
- The aspheric terms are printed with five decimals, which is too coarse for the 8th and higher
  orders: real rays through the edge of the pupil do not focus.
