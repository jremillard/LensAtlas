# Wide-angle lens, 6 elements, 3.999 mm, f/1.8

- lens: US10203486B2/embodiment-3
- source: US10203486B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.999
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.999 mm at
f/1.8, with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.547263087 | 1.067 | 1.544 / 55.96 | element 1, asphere |
| 2 | 2.662712721 | 3.893 | air | asphere |
| 3 | -28.88634478 | 4.332 | 1.643 / 22.47 | element 2, asphere |
| 4 | -24.30929472 | 0.533 | air | asphere |
| 5 | -24.82158481 | 2.816 | 1.544 / 55.96 | element 3, asphere |
| 6 | -5.833576339 | 0.533 | air | asphere |
| 7 | infinity | 0.533 | air | stop |
| 8 | 7.558437175 | 3.124 | 1.544 / 55.96 | element 4, asphere |
| 9 | -5.964333797 | 0.533 | air | asphere |
| 10 | -13.71086686 | 1.067 | 1.643 / 22.47 | element 5, asphere |
| 11 | 3.896060474 | 0.603 | air | asphere |
| 12 | 5.578045133 | 3.637 | 1.544 / 55.96 | element 6, asphere |
| 13 | -10.9782076 | 1.861 | air | asphere |
| 14 | infinity | 1.067 | 1.517 / 64.13 |  |
| 15 | infinity | 1.069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -19.41404 | -6.045865E-04 | 5.2187E-06 | 2.770496E-09 | 0 |
| 2 | -0.5281141 | -2.48619E-03 | 1.741766E-04 | -7.297705E-06 | 0 |
| 3 | 37.95835 | -6.471595E-07 | 4.318362E-06 | 1.35496E-06 | 6.203072E-09 |
| 4 | -33.51217 | 9.952926E-04 | 7.604463E-05 | 3.6015E-06 | -4.824916E-07 |
| 5 | 2.29389 | 1.661026E-03 | 6.912698E-05 | -6.164648E-06 | -1.157494E-07 |
| 6 | -0.04662394 | 3.015079E-04 | 2.979464E-06 | -1.598236E-06 | 3.395097E-08 |
| 8 | 1.323445 | -1.137148E-03 | -4.767317E-05 | 4.052777E-06 | -9.104622E-07 |
| 9 | -2.651127 | -5.955102E-04 | -1.309752E-04 | 3.935948E-06 | -2.472345E-07 |
| 10 | -71.19537 | -8.873309E-03 | 5.234795E-04 | -4.2993E-05 | 2.247266E-06 |
| 11 | -0.1131008 | -7.920514E-03 | 1.757302E-04 | -1.414302E-05 | 5.939014E-08 |
| 12 | 0.3448095 | 1.533477E-04 | -2.064479E-05 | 1.590306E-06 | -2.867026E-08 |
| 13 | -7.545347 | -4.069689E-04 | 1.725698E-04 | 2.925971E-06 | 6.673761E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.999 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.157 | mm | 0.0573 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 172.66 | mm | 1.38 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.283 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.651 | mm | 0.0532 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.576 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.347 | mm | 0.0588 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 174.108): printed 172.66 is at the 555 nm reference
  wavelength; d-line index gives 174.11.
