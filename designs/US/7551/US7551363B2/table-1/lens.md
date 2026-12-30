# Projection lens, 7 elements, 5.193 mm

- lens: US7551363B2/table-1
- source: US7551363B2
- example: Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Young Optics Inc. from the patent "Fixed-focus lens". It has 7 elements and 2
aspheric surfaces. The focal length is 5.193 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.065 | 5.52 | 1.49 / 57.4 | element 1, asphere |
| 2 | 22.487 | 20.3 | air | asphere |
| 3 | -381.932 | 1.84 | 1.74 / 49.3 | element 2 |
| 4 | 14.974 | 56.12 | air |  |
| 5 | 30.988 | 3.54 | 1.72 / 38 | element 3 |
| 6 | 137.156 | 24.29 | air |  |
| 7 | infinity | 5.88 | air | stop |
| 8 | 70.074 | 4.21 | 1.49 / 70.4 | element 4 |
| 9 | -11.748 | 1.98 | 1.81 / 33.3 | element 5 |
| 10 | -23.884 | 13.54 | air |  |
| 11 | 25.142 | 1.38 | 1.76 / 27.5 | element 6 |
| 12 | 13.696 | 8.09 | 1.49 / 70.4 | element 7 |
| 13 | -22.802 | 1.94 | air |  |
| 14 | infinity | 10 | 1.52 / 64.2 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 3 | 1.49 / 70.4 |  |
| 17 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -78.2722 | 2.707137E-05 | -2.742295E-08 | 1.452793E-11 | -8.520586E-16 |
| 2 | -7.20955 | 6.415367E-05 | -4.696068E-08 | -8.261424E-11 | 7.961801E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.193 | mm | 0.0208 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent.
