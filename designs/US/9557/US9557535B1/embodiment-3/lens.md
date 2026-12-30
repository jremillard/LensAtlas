# Miniature camera lens, 5 elements, 2.76 mm, f/2.05

- lens: US9557535B1/embodiment-3
- source: US9557535B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.05
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.76 mm at f/2.05, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.537 | 0.24 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.005 | 0.098 | air | asphere |
| 3 | infinity | -0.046 | air | stop |
| 4 | 2.419 | 0.451 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.386 | 0.278 | air | asphere |
| 6 | -17.632 | 0.301 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.025 | 0.086 | air | asphere |
| 8 | 6.083 | 1.089 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.821 | 0.282 | air | asphere |
| 10 | 44.829 | 0.355 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.826 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.1862 | -3.0154E-02 | 2.1252E-01 | 2.4079E-01 | -1.3773E+00 | 2.1388E+00 | -1.1471E+00 | 0 |
| 2 | -83.984 | 1.7649E-01 | 4.8686E-01 | -1.2494E+00 | 1.8173E+00 | -8.7316E-01 | 5.1145E-02 | 0 |
| 4 | -22.419 | 3.3718E-01 | 1.2687E-01 | -1.5094E+00 | 3.0783E+00 | -2.445E+00 | 0 | 0 |
| 5 | -2.1326 | -2.9827E-01 | 1.9651E-01 | -1.0484E+00 | 1.4575E+00 | -1.037E+00 | 0 | 0 |
| 6 | -12.459 | -6.8439E-01 | 5.6813E-01 | -1.9559E+00 | 2.863E+00 | -1.0905E+00 | 0 | 0 |
| 7 | -67.666 | -1.8669E-01 | -1.7278E-01 | 7.0708E-01 | -7.7236E-01 | 3.6501E-01 | 0 | 0 |
| 8 | 26.595 | -5.8747E-02 | 2.106E-01 | -7.5742E-01 | 1.9033E+00 | -2.5682E+00 | 1.7195E+00 | -4.6052E-01 |
| 9 | -4.5051 | -3.3126E-01 | 6.2861E-01 | -8.2805E-01 | 7.4788E-01 | -3.2147E-01 | 4.9417E-02 | 0 |
| 10 | -34.022 | -2.3558E-01 | 4.0838E-02 | 8.5739E-02 | -1.0045E-01 | 5.8485E-02 | -1.6547E-02 | 1.7758E-03 |
| 11 | -4.8889 | -1.7051E-01 | 1.0901E-01 | -5.149E-02 | 1.4614E-02 | -2.2402E-03 | 1.2787E-04 | 3.1531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.17 | mm | 0.0734 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 2, 6, 9,
  10, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
