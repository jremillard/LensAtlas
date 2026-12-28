# Wide-angle lens, 7 elements, 3.7 mm, f/1.2

- lens: US10606033B2/table-9
- source: US10606033B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/1.2,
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
- Half field: 70.0003 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9458289 | 6.763 | 1.497 / 81.61 | element 1 |
| 2 | 10.8405598 | 6.93 | air |  |
| 3 | -66.97315291 | 4.236 | 1.497 / 81.61 | element 2 |
| 4 | 5.919261013 | 8.213 | air |  |
| 5 | 20.24799947 | 5.315 | 1.565 / 54.5 | element 3, asphere |
| 6 | -6.960408704 | -1.233 | air | asphere |
| 7 | infinity | 2.239 | air | stop |
| 8 | 12.13055189 | 3.99 | 1.565 / 58 | element 4, asphere |
| 9 | -12.94165934 | 0.104 | air | asphere |
| 10 | -35.63020232 | 1.161 | 1.661 / 20.4 | element 5, asphere |
| 11 | 4.699316236 | 0.67 | air | asphere |
| 12 | 5.545669865 | 3.709 | 1.565 / 58 | element 6, asphere |
| 13 | -28.21381415 | 1.25 | air | asphere |
| 14 | 9.280768369 | 1.524 | 1.661 / 20.4 | element 7, asphere |
| 15 | 7.814031928 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -16.2151 | -1.852939E-04 | -2.358871E-06 | -7.757225E-09 | 8.671595E-09 |
| 6 | -0.3205843 | 5.921411E-04 | -1.079554E-06 | -2.125122E-07 | 1.070195E-08 |
| 8 | -3.949323 | 2.986636E-04 | 2.117306E-05 | -3.0154E-07 | 7.441789E-09 |
| 9 | 3.405073 | 5.091138E-04 | -2.656989E-05 | 3.838327E-07 | 1.106316E-08 |
| 10 | 43.84252 | 3.717279E-06 | -7.027377E-05 | 2.30834E-07 | 4.774476E-08 |
| 11 | -3.791675 | 9.868087E-04 | -4.854722E-05 | -2.115132E-06 | 8.591432E-08 |
| 12 | -4.569282 | 1.28773E-03 | 4.963414E-05 | -2.274142E-06 | 6.341487E-08 |
| 13 | 27.54744 | -7.359233E-04 | 1.664292E-04 | -2.439957E-06 | 2.079774E-07 |
| 14 | 2.200788 | -5.075236E-03 | -6.448258E-05 | 8.434158E-06 | -5.327453E-07 |
| 15 | -5.88109 | -2.194556E-03 | -9.316784E-05 | 5.831964E-07 | 5.216406E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7004 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -35.421 | mm | 0.283 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.711 | mm | 0.0857 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.832 | mm | 0.0787 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.722 | mm | 0.0938 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.155 | mm | 0.0492 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.516 | mm | 0.0681 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -126.918 | mm | 1.02 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.20985): printed element focal length is about 1%
  off the listed index (high-dispersion n=1.661 element), apparently computed at another wavelength.
