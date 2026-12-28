# Wide-angle lens, 7 elements, 4.199 mm, f/1.2

- lens: US9989739B2/table-9
- source: US9989739B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.199
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 4.199 mm at f/1.2,
with a half field of 70 degrees.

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
- Half field: 70.0024 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.61792683 | 2.411 | 1.497 / 81.61 | element 1 |
| 2 | 12.68763338 | 7.462 | air |  |
| 3 | -486.8597876 | 2.495 | 1.497 / 81.61 | element 2 |
| 4 | 9.631135274 | 7.111 | air |  |
| 5 | -15.1878868 | 18.027 | 1.565 / 58 | element 3, asphere |
| 6 | -9.777714777 | 1.381 | air | asphere |
| 7 | infinity | -1.331 | air | stop |
| 8 | 9.563515517 | 8.313 | 1.54 / 59.46 | element 4 |
| 9 | -22.12382624 | 0.05 | air |  |
| 10 | -329.152625 | 1.632 | 1.65 / 21.4 | element 5, asphere |
| 11 | 6.548784505 | 2.119 | air | asphere |
| 12 | 10.75216906 | 5.096 | 1.497 / 81.61 | element 6 |
| 13 | -9.193231417 | 0.05 | air |  |
| 14 | 77.87326652 | 3.055 | 1.65 / 21.4 | element 7, asphere |
| 15 | 26.23557253 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.093362 | -2.174621E-04 | -5.693067E-07 | -1.052689E-08 | -2.723416E-12 |
| 6 | -2.411631 | -1.293193E-04 | 5.233277E-07 | -2.283205E-09 | 3.996551E-12 |
| 10 | 50 | -6.797432E-05 | -1.952709E-05 | 5.436297E-07 | -6.508666E-09 |
| 11 | -0.6207054 | -1.054489E-04 | -2.091586E-05 | 7.74743E-07 | -7.281772E-09 |
| 14 | 48.8603 | -1.343012E-03 | -1.323314E-05 | -5.764588E-07 | 1.421125E-08 |
| 15 | 14.39181 | -1.188189E-03 | -4.816357E-05 | 1.661783E-06 | -1.829514E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1986 | mm | 0.0168 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -44.425 | mm | 0.355 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.929 | mm | 0.151 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.96 | mm | 0.176 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.58 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.778 | mm | 0.0782 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.873 | mm | 0.087 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -61.812 | mm | 0.494 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element5` (calculated -9.85963), `f_element7` (calculated -62.3219):
  element focal lengths are computed at the 555 nm reference wavelength, the printed indices are
  d-line values (about 1% difference for high-dispersion material).
