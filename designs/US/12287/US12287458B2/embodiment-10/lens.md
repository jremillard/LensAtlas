# Camera lens, 5 elements, 10.86 mm, f/3.4

- lens: US12287458B2/embodiment-10
- source: US12287458B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.86
- f_number: 3.4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 10.86 mm at f/3.4, with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.577 | air | stop |
| 2 | 2.534 | 0.866 | 1.544 / 56 | element 1, asphere |
| 3 | 13.178 | 0.1 | air | asphere |
| 4 | 7.024 | 0.448 | 1.7 / 17 | element 2, asphere |
| 5 | 3.996 | 3.619 | air | asphere |
| 6 | -8.884 | 0.433 | 1.566 / 37.4 | element 3, asphere |
| 7 | 18.362 | 0.571 | air | asphere |
| 8 | 24.895 | 1.185 | 1.66 / 20.4 | element 4, asphere |
| 9 | -14.497 | 0.157 | air | asphere |
| 10 | -35.476 | 0.39 | 1.544 / 56 | element 5, asphere |
| 11 | 5.165 | 0.3 | air | asphere |
| 12 | infinity | 0.376 | 1.517 / 64.2 |  |
| 13 | infinity | 0.975 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0066448 | 7.3047E-04 | 2.4805E-04 | 1.8229E-04 | -5.3199E-06 | -1.0325E-05 | 2.1479E-06 | 2.4927E-06 |
| 3 | 50 | 1.3737E-03 | 1.5545E-04 | -1.305E-04 | -4.8379E-06 | 3.6663E-06 | 6.4699E-06 | 9.6708E-07 |
| 4 | 6.4509 | 6.0413E-03 | -1.2545E-03 | 2.0749E-03 | -1.7926E-03 | 7.8806E-04 | -1.6757E-04 | 1.3512E-05 |
| 5 | 3.3592 | 7.8762E-03 | -1.4492E-03 | 2.5852E-03 | -1.0255E-03 | -2.0333E-05 | 1.4435E-04 | -2.2984E-05 |
| 6 | 15.508 | -5.6979E-03 | -9.3092E-03 | -1.1186E-04 | 1.569E-03 | -6.2782E-04 | 1.0872E-04 | -6.8654E-06 |
| 7 | -56.836 | -1.5947E-02 | 9.1836E-04 | -9.0274E-04 | 3.0561E-04 | -4.7944E-05 | 4.7533E-06 | -2.2059E-07 |
| 8 | -58.726 | -3.4726E-02 | 4.522E-03 | 3.5787E-03 | -1.8354E-03 | 3.5462E-04 | -3.2059E-05 | 1.1233E-06 |
| 9 | 4.6193 | -9.1248E-03 | -1.3475E-02 | 7.3945E-03 | -1.6079E-03 | 1.5372E-04 | -3.2134E-06 | -4.3518E-07 |
| 10 | 0.3022 | -5.6009E-02 | 2.7212E-02 | -9.1863E-03 | 1.776E-03 | -1.9928E-04 | 1.293E-05 | -4.4979E-07 |
| 11 | -71.816 | -5.9634E-02 | 3.4371E-02 | -1.1482E-02 | 2.1425E-03 | -2.3289E-04 | 1.4722E-05 | -5.0288E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 2.21E-08 |
| 10 | 6.4869E-09 |
| 11 | 7.1806E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.86 | mm | 0.0434 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.1 | mm | 0.113 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.52 | mm | 0.0842 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.05 | mm | 0.112 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.26 | mm | 0.0661 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
