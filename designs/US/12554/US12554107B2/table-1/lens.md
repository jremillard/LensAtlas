# Wide-angle lens, 7 elements, 2.87 mm, f/1.85

- lens: US12554107B2/table-1
- source: US12554107B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 1.85
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Ultra wide angle lens
and imaging device". It has 7 elements and 2 aspheric surfaces. The focal length is 2.87 mm at
f/1.85, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.846 | 1 | 1.804 / 46.57 | element 1 |
| 2 | 4.601 | 4.356 | air |  |
| 3 | -12.548 | 0.617 | 1.488 / 70.42 | element 2 |
| 4 | 4.337 | 1.543 | air |  |
| 5 | 21.284 | 1.634 | 1.805 / 25.48 | element 3 |
| 6 | -21.284 | 1.534 | air |  |
| 7 | 21.877 | 4.106 | 1.729 / 54.67 | element 4 |
| 8 | -7.313 | 0.071 | air |  |
| 9 | infinity | 0.083 | air | stop in the patent, stop |
| 10 | 7.686 | 2.887 | 1.593 / 68.53 | 9 in the patent, element 5 |
| 11 | -4.574 | 0.697 | 1.762 / 26.61 | 10 in the patent, element 6 |
| 12 | 7.218 | 1.808 | air | 11 in the patent |
| 13 | 7.483 | 3.468 | 1.554 / 71.72 | 12 in the patent, element 7, asphere |
| 14 | -7.516 | 2.3 | air | 13 in the patent, asphere |
| 15 | infinity | 0.4 | 1.517 / 64.21 | 14 in the patent |
| 16 | infinity | 0.945 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -3.595 | 9.017E-05 | 4.796E-05 | -3.474E-06 | 1.942E-07 | -3.486E-09 |
| 14 | -2.602 | 3.606E-04 | -1.788E-05 | 4.611E-06 | -2.012E-07 | 4.248E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
