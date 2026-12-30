# Camera lens, 4 elements, 2.019 mm

- lens: US7457053B2/embodiment-2
- source: US7457053B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.019
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging optical
system". It has 4 elements and 4 aspheric surfaces. The focal length is 2.019 mm, with a half field
of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 0.8493 | 0.25 | 1.4431 / 49 | element 1, asphere |
| 3 | infinity | 0.6 | 1.474 / 65.4 |  |
| 4 | infinity | 0.0789 | 1.4821 / 51.3 | element 2 |
| 5 | 2.281 | 0.3036 | air | asphere |
| 6 | 1.3276 | 0.0894 | 1.4431 / 49 | element 3, asphere |
| 7 | infinity | 0.4 | 1.474 / 65.4 |  |
| 8 | infinity | 0.1458 | 1.4431 / 49 | element 4 |
| 9 | 1.9554 | 0.633 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.163162 | -1.5643E-01 | 5.19699E-01 | -1.63154E+00 |
| 5 | -70.1805 | 2.23508E-01 | -1.1752E-01 | 2.258403E+00 |
| 6 | -35.9372 | -1.905E-02 | -1.59915E+00 | 9.04728E-01 |
| 9 | -4.27854 | -1.8522E-01 | -2.3443E-01 | 5.6815E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.019 | mm | 0.00808 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
