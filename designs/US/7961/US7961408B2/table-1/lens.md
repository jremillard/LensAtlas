# Wide-angle lens, 5 elements, 2.294 mm

- lens: US7961408B2/table-1
- source: US7961408B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.294
- f_number: not given
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Create Electronic Optical Co., Ltd. from the patent "Five-lens image lens
system". It has 5 elements and 4 aspheric surfaces. The focal length is 2.294 mm, with a half field
of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.17 | 0.7 | 1.543 / 55.5 | element 1, asphere |
| 2 | 1.686 | 0.54 | air | asphere |
| 3 | 3.733 | 0.4 | 1.585 / 30 | element 2, asphere |
| 4 | 2.268 | 0.15 | air | asphere |
| 5 | 9.677 | 1.69 | 1.697 / 55.4 | element 3, stop |
| 6 | -1.9 | 0.05 | air |  |
| 7 | 4.518 | 1.92 | 1.697 / 55.4 | element 4 |
| 8 | -2 | 0.5 | 1.847 / 23.8 | element 5 |
| 9 | -27.377 | 0.76 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -411.03278 | 1.05E-02 | 0 |
| 2 | 1.36376 | -3.758E-02 | 0 |
| 3 | -15.66895 | -1.3456E-01 | 8.5E-04 |
| 4 | 3.66812 | -1.6242E-01 | -5.56E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.294 | mm | 0.00918 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
