# Wide-angle lens, 5 elements, 2.462 mm

- lens: US7961408B2/table-9
- source: US7961408B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.462
- f_number: not given
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Create Electronic Optical Co., Ltd. from the patent "Five-lens image lens
system". It has 5 elements and 3 aspheric surfaces. The focal length is 2.462 mm, with a half field
of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.5368 | 0.58 | 1.543 / 55.5 | element 1, asphere |
| 2 | 1.9734 | 0.86 | air | asphere |
| 3 | 7.7013 | 2.03 | 1.607 / 27 | element 2, asphere |
| 4 | 3.1242 | 0.37 | air |  |
| 5 | 6.3582 | 2.15 | 1.744 / 44.9 | element 3, stop |
| 6 | -2.8769 | 0.98 | air |  |
| 7 | 4.7313 | 1.59 | 1.696 / 55.4 | element 4 |
| 8 | -2.5846 | 0.81 | 1.846 / 23.8 | element 5 |
| 9 | 186 | 0.98 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 1.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 114.90755 | 5.0821E-03 | 6E-05 |
| 2 | 0.55265 | -5.8137E-03 | 0 |
| 3 | -66.76446 | -2.2212E-03 | -3.77E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
