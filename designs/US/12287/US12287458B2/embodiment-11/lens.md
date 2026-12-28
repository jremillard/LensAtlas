# Camera lens, 5 elements, 18.97 mm, f/3.25

- lens: US12287458B2/embodiment-11
- source: US12287458B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.97
- f_number: 3.25
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 18.97 mm at f/3.25, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.997 | 1.457 | 1.544 / 56 | element 1, asphere |
| 2 | 28.864 | 0.4 | air | asphere |
| 3 | infinity | -0.3 | air | stop |
| 4 | 8.688 | 0.32 | 1.679 / 18.4 | element 2, asphere |
| 5 | 4.946 | 4.395 | air | asphere |
| 6 | 49.73 | 0.475 | 1.544 / 56 | element 3, asphere |
| 7 | 6.576 | 0.179 | air | asphere |
| 8 | 177.395 | 0.822 | 1.669 / 19.5 | element 4, asphere |
| 9 | -13.267 | 1.087 | air | asphere |
| 10 | 19.024 | 0.45 | 1.634 / 23.8 | element 5, asphere |
| 11 | 9.425 | 5 | air | asphere |
| 12 | infinity | 0.439 | 1.517 / 64.2 |  |
| 13 | infinity | 1.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.038964 | 4.0284E-04 | -2.7392E-05 | 1.5616E-05 | -2.821E-06 | 3.1575E-07 | -1.2488E-08 | 0 |
| 2 | -84.186 | 1.5079E-03 | 5.2414E-06 | 8.3956E-06 | -7.2788E-07 | -1.0642E-07 | 1.0585E-08 | 0 |
| 4 | -8.1521 | -3.4913E-03 | 1.0331E-03 | -8.787E-05 | 4.2836E-06 | -3.3119E-07 | 2.9078E-08 | 0 |
| 5 | 0.63113 | -6.1885E-03 | 1.2615E-03 | -1.4377E-04 | 1.9615E-05 | -2.5505E-06 | 1.8913E-07 | 0 |
| 6 | -90 | -2.0159E-02 | 9.6566E-04 | -2.0415E-04 | 2.383E-05 | -9.7472E-07 | -5.3381E-07 | 6.0757E-08 |
| 7 | -16.487 | -1.0316E-02 | 1.5518E-04 | -4.1989E-05 | 3.83E-06 | -5.6849E-07 | 4.1562E-08 | 1.0048E-09 |
| 8 | 50 | 1.7782E-03 | -2.9228E-04 | 1.5507E-04 | -1.2661E-05 | 2.452E-07 | -6.188E-10 | 4.2731E-10 |
| 9 | -15.253 | -4.6986E-04 | -2.0556E-04 | 1.7536E-04 | -1.1688E-05 | 1.1576E-06 | -1.795E-07 | 8.4679E-09 |
| 10 | 12.708 | -1.1219E-02 | -1.5632E-04 | 1.3442E-04 | -1.8407E-05 | 1.1206E-06 | -4.2551E-08 | 8.8227E-10 |
| 11 | -0.24801 | -1.1516E-02 | 4.1359E-04 | 1.4652E-05 | -1.2424E-06 | -4.1362E-07 | 4.6172E-08 | -1.466E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.97 | mm | 0.0759 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.36 | mm | 0.0669 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.51 | mm | 0.14 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.99 | mm | 0.112 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.48 | mm | 0.148 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.01 | mm | 0.24 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
