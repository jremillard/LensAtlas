# Camera lens, 6 elements, 6.2 mm, f/1.65

- lens: US10520704B2/embodiment-3
- source: US10520704B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 1.65
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image capturing
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is 6.2
mm at f/1.65, with a half field of 28.7 degrees.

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
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8 | 2.115 | 1.569 / 56 | element 1 |
| 2 | 4.764 | 1.967 | air |  |
| 3 | -2.936 | 1.014 | 1.639 / 23.5 | element 2, asphere |
| 4 | -11.095 | 0.1 | air | asphere |
| 5 | 14.623 | 2.217 | 1.954 / 32.3 | element 3 |
| 6 | -11.643 | 0.109 | air |  |
| 7 | infinity | 2.861 | air | stop |
| 8 | 6.427 | 2.56 | 1.534 / 55.9 | element 4, asphere |
| 9 | -7.946 | 0.043 | air | asphere |
| 10 | infinity | 0.057 | air |  |
| 11 | 23.968 | 2.522 | 1.534 / 55.9 | element 5, asphere |
| 12 | -3.115 | 0.202 | air | asphere |
| 13 | -2.007 | 1.12 | 1.639 / 23.5 | element 6, asphere |
| 14 | -7.808 | 2 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 1.121 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.7121 | -8.7736E-04 | 3.9279E-05 | 0 | 0 |
| 4 | -42.039 | 3.6919E-03 | -4.3343E-05 | 0 | 0 |
| 8 | -2.0098 | -5.9049E-04 | -2.0503E-05 | 7.1409E-06 | 0 |
| 9 | -10.129 | -3.6077E-03 | 4.0664E-04 | -6.5785E-06 | 0 |
| 11 | 21.224 | -1.1378E-03 | 6.1745E-05 | 2.6049E-05 | -2.2182E-06 |
| 12 | -7.4612 | -9.267E-03 | 1.1743E-03 | -6.6886E-05 | 1.4302E-06 |
| 13 | -4.01 | 4.4096E-04 | 1.1591E-04 | -4.8621E-06 | 6.9113E-07 |
| 14 | -44.503 | 1.2431E-02 | -1.0437E-03 | 5.3537E-05 | -2.7836E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.13 | mm | 0.217 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.09 | mm | 0.0567 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.1 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
