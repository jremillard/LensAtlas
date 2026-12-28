# Miniature camera lens, 6 elements, 6.08 mm, f/1.8

- lens: US9753249B2/table-15
- source: US9753249B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 1.8
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 6.08 mm at f/1.8, with a half field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.329 | 0.75 | 1.544 / 56 | element 1, asphere |
| 2 | 7.877 | 0.821 | air | asphere |
| 3 | 22.675 | 1.312 | 1.544 / 56 | element 2, asphere |
| 4 | -12.95 | 3.566 | air | asphere |
| 5 | infinity | -0.245 | air | stop |
| 6 | 6.865 | 1.125 | 1.544 / 56 | element 3, asphere |
| 7 | 7.61 | 0.583 | air | asphere |
| 8 | -7.047 | 1.381 | 1.544 / 56 | element 4, asphere |
| 9 | -6.001 | 0.1 | air | asphere |
| 10 | 3.989 | 3.424 | 1.544 / 56 | element 5, asphere |
| 11 | -6.281 | 0.112 | air | asphere |
| 12 | -10.436 | 3.295 | 1.66 / 20.4 | element 6, asphere |
| 13 | 6.451 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.779 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -8.5655 | 6.5569E-04 | 1.6317E-05 | 0 |
| 2 | 3.2778 | -6.3077E-04 | -4.427E-05 | 0 |
| 3 | -80.537 | -2.5523E-04 | -1.0758E-05 | 0 |
| 4 | -7.7148 | 7.6516E-04 | 1.0685E-04 | 0 |
| 6 | -16.37 | 4.8739E-08 | -2.2634E-04 | 1.1611E-05 |
| 7 | -26.193 | -4.2134E-03 | 2.4983E-04 | 0 |
| 8 | -9 | 2.8678E-03 | 9.2159E-05 | 0 |
| 9 | -3.3132 | 8.5783E-04 | 4.556E-06 | 0 |
| 10 | -2.2285 | -7.964E-04 | 1.1818E-06 | 0 |
| 11 | -3.9928 | -4.2599E-04 | 3.6594E-06 | 0 |
| 12 | 4.5646 | 1.2534E-03 | 1.0063E-05 | 0 |
| 13 | 0.077587 | 2.0069E-03 | 9.7782E-05 | -2.3197E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.0243 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.73 | mm | 0.0618 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.35 | mm | 0.123 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 84.12 | mm | 0.673 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 50.71 | mm | 0.406 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
