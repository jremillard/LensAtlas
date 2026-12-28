# Miniature camera lens, 6 elements, 5.68 mm, f/2.1

- lens: US9753249B2/table-18
- source: US9753249B2
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 2.1
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.68 mm at f/2.1, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.521 | 0.75 | 1.544 / 56 | element 1, asphere |
| 2 | 8.632 | 0.943 | air | asphere |
| 3 | 166.405 | 1.158 | 1.544 / 56 | element 2, asphere |
| 4 | -11.997 | 5.298 | air | asphere |
| 5 | infinity | -0.154 | air | stop |
| 6 | 7.654 | 1.196 | 1.544 / 56 | element 3, asphere |
| 7 | 11.61 | 0.281 | air | asphere |
| 8 | -9.999 | 1.252 | 1.544 / 56 | element 4, asphere |
| 9 | -7.153 | 0.1 | air | asphere |
| 10 | 4.176 | 2.307 | 1.544 / 56 | element 5, asphere |
| 11 | -6.732 | 0.112 | air | asphere |
| 12 | 46.79 | 1.519 | 1.66 / 20.4 | element 6, asphere |
| 13 | 3.578 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 3.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -14.76 | 9.8043E-04 | 1.399E-06 | 0 |
| 2 | 2.584 | -2.1692E-04 | -5.1302E-05 | 0 |
| 3 | -16 | -2.1145E-04 | 1.9655E-05 | 0 |
| 4 | -6.6098 | 2.1628E-03 | 5.1845E-05 | 4.7575E-06 |
| 6 | -13.243 | -3.2873E-04 | -3.2844E-04 | -2.1862E-05 |
| 7 | -64.729 | -4.8061E-03 | 6.346E-05 | -6.646E-06 |
| 8 | -14.914 | 2.576E-03 | 2.4844E-04 | 0 |
| 9 | -4.1609 | 9.9053E-04 | 1.2523E-04 | 0 |
| 10 | -3.6384 | -9.1707E-04 | -2.2201E-04 | 0 |
| 11 | -0.60449 | -7.6337E-04 | -5.7438E-05 | 0 |
| 12 | -58 | -1.8617E-03 | 2.2887E-05 | 0 |
| 13 | 0.14469 | -1.8759E-03 | -2.1376E-04 | -2.1452E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.6 | mm | 0.0688 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.62 | mm | 0.165 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 37.31 | mm | 0.298 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 40 | mm | 0.32 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.12 | mm | 0.041 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
