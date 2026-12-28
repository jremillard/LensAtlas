# Wide-angle lens, 8 elements, 2.869 mm, f/2.4

- lens: US12276779B2/table-4
- source: US12276779B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.869
- f_number: 2.4
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens,
camera module and camera". It has 8 elements and 4 aspheric surfaces. The focal length is 2.869 mm
at f/2.4, with a half field of 86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.444544 | 0.948576 | 1.901 / 37.05 | element 1 |
| 2 | 2.478588 | 1.979128 | air |  |
| 3 | -7.276827 | 1.503437 | 1.808 / 40.92 | element 2, asphere |
| 4 | -24.800514 | 0.619772 | air | asphere |
| 5 | -6.76866 | 0.799977 | 2.001 / 25.44 | element 3 |
| 6 | -3.96491 | 0.097371 | air |  |
| 7 | infinity | 0.498173 | air | stop in the patent, stop |
| 8 | -6.659714 | 1.138742 | 1.456 / 90.27 | 7 in the patent, element 4 |
| 9 | -2.84442 | 0.591979 | air | 8 in the patent |
| 10 | 18.410316 | 1.394841 | 1.593 / 68.53 | 9 in the patent, element 5 |
| 11 | -5.273844 | 0.706392 | air | 10 in the patent |
| 12 | -6.653891 | 0.449775 | 1.762 / 26.61 | 11 in the patent, element 6 |
| 13 | 3.522044 | 2.114917 | 1.593 / 68.53 | 12 in the patent, element 7 |
| 14 | -19.868479 | 0.199853 | air | 13 in the patent |
| 15 | 8.927626 | 1.457178 | 1.497 / 81.52 | 14 in the patent, element 8, asphere |
| 16 | -20 | 0.953293 | air | 15 in the patent, asphere |
| 17 | infinity | 0.5 | 1.517 / 64.21 | 16 in the patent |
| 18 | infinity | 2.046675 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.056794 | 6.877634E-03 | -1.489699E-04 | -5.843273E-05 | 4.807285E-06 | 0 |
| 4 | -49.785479 | 1.790657E-02 | 1.159873E-03 | 4.991502E-05 | 3.981873E-05 | 0 |
| 15 | 4.409979 | -9.243431E-04 | -5.623354E-05 | -8.185366E-08 | -6.693897E-07 | 1.425841E-08 |
| 16 | -3.477865 | 1.122641E-03 | -7.09766E-05 | 1.075966E-05 | -1.610196E-06 | 5.136719E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.869 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
