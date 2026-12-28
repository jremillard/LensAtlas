# Camera lens, 6 elements, 8.87 mm, f/1.65

- lens: US9753249B2/table-12
- source: US9753249B2
- example: Table 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.87
- f_number: 1.65
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 6 elements and 6 aspheric surfaces. The focal length is 8.87 mm
at f/1.65, with a half field of 19.8 degrees.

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
- Half field: 19.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.99 | 0.75 | 1.603 / 38 | element 1 |
| 2 | 7.094 | 1.095 | air |  |
| 3 | 11.015 | 1.913 | 1.804 / 46.6 | element 2 |
| 4 | 43.579 | 5.616 | air |  |
| 5 | 6.137 | 1.267 | 1.544 / 56 | element 3, asphere |
| 6 | 6.578 | 0.683 | air | asphere |
| 7 | infinity | 0.592 | air | stop |
| 8 | -8.932 | 3.372 | 1.741 / 52.6 | element 4, conic |
| 9 | -7.429 | 0.1 | air | conic |
| 10 | 5.624 | 3.924 | 1.544 / 56 | element 5, asphere |
| 11 | -9.662 | 0.146 | air | asphere |
| 12 | -12.333 | 3.322 | 1.66 / 20.4 | element 6, asphere |
| 13 | 7.231 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 2.224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -1.6343 | 3.1621E-05 | 4.1758E-05 |
| 6 | -1.4237 | -9.2043E-04 | 8.8975E-05 |
| 8 | 0.20673 | 0 | 0 |
| 9 | -0.16948 | 0 | 0 |
| 10 | -0.75953 | -1.4529E-04 | -6.2186E-06 |
| 11 | -7.5026 | -5.9395E-05 | -1.1683E-05 |
| 12 | 0.082804 | 1.2932E-03 | -3.4402E-05 |
| 13 | 0.28098 | 1.9761E-03 | 4.559E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.87 | mm | 0.0355 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.14 | mm | 0.121 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.87 | mm | 0.143 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 83.6 | mm | 0.669 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 30.48 | mm | 0.244 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.18 | mm | 0.0574 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
