# Wide-angle lens, 6 elements, 3.623 mm, f/2.7

- lens: US9759891B2/table-2
- source: US9759891B2
- example: Table 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.623
- f_number: 2.7
- half_field_deg: 74.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CALIN TECHNOLOGY CO., LTD. from the patent "Wide angle lens". It has 6 elements
and 2 aspheric surfaces. The focal length is 3.623 mm at f/2.7, with a half field of 74.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.7 (focal length divided by entrance pupil diameter).
- Half field: 74.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.994 | 0.8 | 1.770652 / 49.6825 | element 1 |
| 2 | 4.000 | 3.539 | air |  |
| 3 | 5.626 | 2.716 | 1.772499 / 49.5984 | element 2 |
| 4 | 3.878 | 0.781 | air |  |
| 5 | 30.784 | 1.825 | 1.509908 / 68.9968 | element 3, asphere |
| 6 | -5.515 | 0.1 | air | asphere |
| 7 | infinity | 0.915 | air | stop |
| 8 | -11.008 | 2.598 | 1.496928 / 72.4257 | element 4 |
| 9 | -3.680 | 3.086 | air |  |
| 10 | 10.274 | 0.8 | 1.899603 / 19.3453 | element 5 |
| 11 | 4.610 | 3.075 | 1.748955 / 50.7253 | element 6 |
| 12 | 237.648 | 4.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 5.79212E-04 | 4.75295E-04 | 4.5E-05 | 9.38E-06 | -7.29E-18 | -5.76E-20 | -4.55E-22 |
| 6 | 0 | 4.035E-03 | 5.09E-04 | 2E-05 | 1.67E-05 | -7.31E-18 | -5.77E-20 | -4.55E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.623 | mm | 0.0145 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
