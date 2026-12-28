# Miniature camera lens, 7 elements, 5.35 mm, f/1.58

- lens: US10520704B2/embodiment-11
- source: US10520704B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 1.58
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 5.35 mm at f/1.58, with a half field of 30.7 degrees.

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
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.448 | 1.2 | 1.545 / 56 | element 1, asphere |
| 2 | 2.006 | 4.308 | air | asphere |
| 3 | -1.798 | 0.8 | 1.671 / 19.5 | element 2, asphere |
| 4 | -2.989 | 0.1 | air | asphere |
| 5 | 11.852 | 0.924 | 1.544 / 56 | element 3, asphere |
| 6 | -11.274 | -0.171 | air | asphere |
| 7 | infinity | 0.241 | air | stop |
| 8 | 5.639 | 2.5 | 1.639 / 23.5 | element 4, asphere |
| 9 | 19.911 | 0.1 | air | asphere |
| 10 | 7.566 | 3.629 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.111 | 0.018 | 1.485 / 53.2 | element 6, asphere |
| 12 | -2.568 | 1.388 | 1.671 / 19.5 | element 7, asphere |
| 13 | -9.601 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.969 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.65625 | -1.9993E-03 | -9.1278E-05 | 2.6145E-06 | 1.3834E-07 |
| 2 | -0.63154 | -3.274E-03 | -3.5866E-04 | -1.1282E-05 | -1.667E-08 |
| 3 | -2.4924 | -3.1092E-03 | -8.0153E-04 | 1.5146E-04 | -7.0283E-06 |
| 4 | -4.8295 | -6.9546E-04 | -2.4911E-04 | 8.6026E-05 | -4.4108E-06 |
| 5 | -33.263 | -4.7405E-03 | 5.9434E-04 | -1.9864E-06 | -7.0044E-07 |
| 6 | 11.5 | -5.414E-03 | 9.6206E-04 | -7.463E-05 | 5.0391E-06 |
| 8 | 1.2022 | -2.9402E-03 | 1.0938E-04 | -1.3678E-05 | -2.2746E-07 |
| 9 | -30.981 | -3.9445E-03 | 1.0257E-04 | -2.4231E-05 | 1.3934E-06 |
| 10 | -6.2881 | -2.927E-03 | 3.5719E-04 | -4.8006E-05 | 1.6735E-06 |
| 11 | -1.0394 | 6.0572E-03 | -2.7453E-04 | -2.4234E-04 | 2.5312E-05 |
| 12 | -1.547 | -1.1783E-02 | 2.1933E-04 | 3.004E-05 | 3.5583E-06 |
| 13 | -12.501 | -2.1109E-04 | 2.9739E-04 | 2.7112E-06 | 6.1424E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.46 | mm | 0.0997 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.21 | mm | 0.0737 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.77 | mm | 0.0862 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.53 | mm | 0.0922 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
