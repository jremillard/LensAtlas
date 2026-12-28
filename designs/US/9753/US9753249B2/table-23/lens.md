# Camera lens, 7 elements, 9.44 mm, f/1.65

- lens: US9753249B2/table-23
- source: US9753249B2
- example: Table 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.44
- f_number: 1.65
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements and 2 aspheric surfaces. The focal length is 9.44 mm
at f/1.65, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.612 | 0.75 | 1.606 / 43.7 | element 1 |
| 2 | -23.335 | 0.972 | air |  |
| 3 | -6.64 | 1.238 | 1.804 / 46.6 | element 2 |
| 4 | -6.486 | 1.013 | air |  |
| 5 | infinity | -0.863 | air | stop |
| 6 | 8.299 | 1.419 | 1.804 / 46.6 | element 3 |
| 7 | 12.832 | 2.717 | air |  |
| 8 | 10.063 | 2.17 | 1.741 / 52.6 | element 4, asphere |
| 9 | -23.938 | 0.1 | air | asphere |
| 10 | 26.302 | 2.083 | 1.804 / 46.6 | element 5 |
| 11 | -10.773 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -10.773 | 3.8 | 1.847 / 23.8 | element 7 |
| 13 | 10.636 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 3.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -1.3805 | -8.0081E-05 | 0 |
| 9 | 2.2395 | 2.9676E-04 | 1.8142E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.44 | mm | 0.0378 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.5 | mm | 0.124 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 75.82 | mm | 0.607 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.64 | mm | 0.205 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.83 | mm | 0.0786 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.75 | mm | 0.078 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
