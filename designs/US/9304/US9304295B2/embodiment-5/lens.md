# Miniature camera lens, 6 elements, 6.19 mm, f/2.4

- lens: US9304295B2/embodiment-5
- source: US9304295B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: 2.4
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.19 mm at f/2.4, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.368 | 0.328 | 1.632 / 23.4 | element 1, asphere |
| 2 | 3.643 | 0.127 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.334 | 0.719 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.907 | 0.248 | air | asphere |
| 6 | 4.225 | 0.617 | 1.544 / 55.9 | element 3, asphere |
| 7 | -14.286 | 0.376 | air | asphere |
| 8 | -3.204 | 0.8 | 1.639 / 23.5 | element 4, asphere |
| 9 | -7.114 | 0.136 | air | asphere |
| 10 | 2.329 | 0.309 | 1.607 / 26.6 | element 5, asphere |
| 11 | 2.701 | 1.411 | air | asphere |
| 12 | 3.399 | 1.182 | 1.535 / 56.3 | element 6, asphere |
| 13 | 2.384 | 0.85 | air | asphere |
| 14 | infinity | 0.34 | 1.517 / 64.2 |  |
| 15 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -40.258 | -9.4671E-03 | 8.691E-03 | -1.0987E-02 | 4.0272E-03 | -5.5758E-04 | 0 | 0 |
| 2 | -6.3075 | -7.7149E-02 | 7.7457E-02 | -5.6914E-02 | 2.0907E-02 | -3.1287E-03 | 0 | 0 |
| 4 | 0.053181 | -7.5476E-02 | 6.2194E-02 | -4.0655E-02 | 1.5611E-02 | -3.4306E-03 | 2.8804E-04 | 0 |
| 5 | 3.6606 | -5.9034E-02 | 4.8354E-03 | 5.2589E-03 | -6.4035E-03 | 1.8702E-03 | -2.2329E-04 | 0 |
| 6 | 1.9576 | -3.758E-02 | -1.6329E-03 | 1.1483E-03 | -3.1733E-04 | -5.7809E-04 | 1.5718E-04 | 0 |
| 7 | -10 | -2.1748E-02 | 1.3639E-03 | 2.7872E-03 | -1.1049E-03 | -1.6904E-05 | 3.1518E-05 | 0 |
| 8 | -0.53943 | -3.0002E-02 | 7.7291E-03 | 9.9562E-03 | -6.988E-03 | 1.7653E-03 | -1.5138E-04 | 0 |
| 9 | -10 | -4.5704E-02 | 2.3201E-02 | -5.4107E-03 | 8.0519E-04 | -1.0879E-04 | 1.617E-05 | 0 |
| 10 | -7.0257 | 2.7201E-02 | -1.2614E-02 | 2.3107E-03 | -2.4106E-04 | -3.9954E-06 | 1.8502E-06 | 0 |
| 11 | -9.7311 | 4.9394E-02 | -2.5767E-02 | 7.3524E-03 | -1.4549E-03 | 1.7676E-04 | -1.16E-05 | 3.1352E-07 |
| 12 | -9.9837 | -2.0858E-02 | -7.9505E-05 | 2.9124E-04 | -7.4072E-05 | 8.3864E-06 | -1.9618E-07 | -1.4022E-08 |
| 13 | -0.92381 | -4.3825E-02 | 7.1994E-03 | -1.056E-03 | 1.0766E-04 | -7.0825E-06 | 2.6614E-07 | -4.3157E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.36 | mm | 0.155 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.18 | mm | 0.0734 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.06 | mm | 0.0485 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.91 | mm | 0.0793 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 21.2 | mm | 0.17 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.13 | mm | 0.201 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
