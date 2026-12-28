# Wide-angle lens, 7 elements, 3.346 mm, f/1.4

- lens: US10606033B2/table-14
- source: US10606033B2
- example: Table 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.346
- f_number: 1.4
- half_field_deg: 86.83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 3.346 mm at
f/1.4, with a half field of 86.83 degrees.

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
- Half field: 86.8332 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.54000753 | 1.542 | 1.497 / 81.61 | element 1 |
| 2 | 8.130670042 | 4.052 | air |  |
| 3 | 42.6600462 | 1.174 | 1.497 / 81.61 | element 2 |
| 4 | 5.141353862 | 4.53 | air |  |
| 5 | -16.18068305 | 7.11 | 1.583 / 30.2 | element 3, asphere |
| 6 | -8.232796061 | -0.007 | air | asphere |
| 7 | infinity | 1.334 | air | stop |
| 8 | 10.48046817 | 3.934 | 1.565 / 58 | element 4, asphere |
| 9 | -6.6487022 | 0.807 | air | asphere |
| 10 | -19.37453025 | 1.268 | 1.661 / 20.4 | element 5, asphere |
| 11 | 4.35425175 | 0.337 | air | asphere |
| 12 | 9.015757257 | 2.638 | 1.565 / 58 | element 6, asphere |
| 13 | -31.31763855 | 0.05 | air | asphere |
| 14 | 6.823404226 | 3.175 | 1.565 / 54.5 | element 7, asphere |
| 15 | -103.6560564 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 3.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -26.40315 | -1.340098E-03 | 2.940553E-05 | -8.52575E-07 | 1.682904E-08 |
| 6 | -5.005242 | -9.149564E-04 | 3.185717E-05 | -9.181561E-07 | 1.707379E-08 |
| 8 | -4.876867 | 6.710561E-04 | 8.992586E-07 | 2.733277E-07 | -1.482143E-08 |
| 9 | -11.10891 | -6.687328E-04 | 1.651346E-05 | -1.890263E-07 | -9.801202E-09 |
| 10 | 14.04491 | -7.323605E-04 | 1.732376E-06 | -2.454137E-07 | 2.942279E-08 |
| 11 | -7.093979 | 4.233795E-04 | -6.767011E-06 | 7.110177E-07 | -2.290236E-08 |
| 12 | -26.33995 | 1.573706E-03 | 1.268394E-05 | -1.370408E-06 | 7.63176E-09 |
| 13 | 15.4476 | 2.359075E-04 | 4.64538E-06 | -3.187194E-07 | -1.442624E-09 |
| 14 | -0.1255719 | -1.315572E-04 | 9.747473E-06 | 8.207641E-07 | -1.917849E-08 |
| 15 | 50 | 1.432773E-03 | 4.487692E-05 | 4.352468E-07 | 8.983065E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3456 | mm | 0.0134 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.046 | mm | 0.16 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.859 | mm | 0.0949 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.476 | mm | 0.172 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.828 | mm | 0.0626 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.651 | mm | 0.101 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.412 | mm | 0.0913 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.26659): printed element focal length is about 1%
  off the listed index (high-dispersion n=1.661 element), apparently computed at another wavelength.
