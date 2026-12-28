# Wide-angle lens, 5 elements, 1.933 mm

- lens: US7961408B2/table-5
- source: US7961408B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.933
- f_number: not given
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Create Electronic Optical Co., Ltd. from the patent "Five-lens image lens
system". It has 5 elements and 4 aspheric surfaces. The focal length is 1.933 mm, with a half field
of 87.5 degrees.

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
- Half field: 87.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.72 | 0.5 | 1.485 / 70.1 | element 1, asphere |
| 2 | 1.472 | 1.25 | air | asphere |
| 3 | 2.243 | 0.67 | 1.8 / 40.8 | element 2, asphere |
| 4 | 1.615 | 0.41 | air | asphere |
| 5 | 11.394 | 1.93 | 1.697 / 55.4 | element 3, stop |
| 6 | -1.95 | 0.16 | air |  |
| 7 | 4.549 | 1.78 | 1.697 / 55.4 | element 4 |
| 8 | -2 | 0.5 | 1.847 / 23.8 | element 5 |
| 9 | -30.882 | 0.8 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -93.51297 | 1.29E-03 | 4E-05 |
| 2 | -0.84112 | 3.64E-03 | 3.12E-03 |
| 3 | -0.94697 | -1.272E-02 | -2.689E-02 |
| 4 | 0.86575 | -2.96E-02 | -4.753E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.933 | mm | 0.00773 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
