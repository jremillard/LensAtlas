# Miniature camera lens, 6 elements, 3.38 mm, f/1.89

- lens: US9810880B2/embodiment-5
- source: US9810880B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 1.89
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.38 mm at f/1.89, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.302 | air | stop |
| 2 | 1.365 | 0.494 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.047 | 0.03 | air | asphere |
| 4 | 2.822 | 0.21 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.673 | 0.234 | air | asphere |
| 6 | infinity | -0.063 | air |  |
| 7 | 3.327 | 0.315 | 1.544 / 55.9 | element 3, asphere |
| 8 | 6.073 | 0.256 | air | asphere |
| 9 | 4.03 | 0.28 | 1.639 / 23.5 | element 4, asphere |
| 10 | 2.958 | 0.313 | air | asphere |
| 11 | 4.981 | 0.602 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.848 | 0.087 | air | asphere |
| 13 | -1.631 | 0.3 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.104 | 0.4 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.7065 | 4.4365E-01 | -7.4984E-01 | 1.3235E+00 | -1.7898E+00 | 1.5E+00 | -6.1242E-01 | 0 |
| 3 | -36.219 | -5.9759E-01 | 2.8091E+00 | -7.3371E+00 | 1.1135E+01 | -9.2266E+00 | 3.1107E+00 | 0 |
| 4 | -7.4297 | -7.8525E-01 | 3.6484E+00 | -9.6355E+00 | 1.5301E+01 | -1.3192E+01 | 4.63E+00 | 0 |
| 5 | -6.7159 | -1.6727E-01 | 1.1497E+00 | -2.8345E+00 | 3.9327E+00 | -2.155E+00 | 2.8459E-02 | 0 |
| 7 | -36.217 | 2.4302E-02 | -3.2089E-01 | 1.9066E+00 | -5.8389E+00 | 8.2284E+00 | -4.0011E+00 | 0 |
| 8 | 9.9616 | -1.9589E-01 | 6.961E-01 | -2.3936E+00 | 4.7377E+00 | -5.3821E+00 | 2.749E+00 | 0 |
| 9 | 8.5263 | -4.4669E-01 | 6.7274E-01 | -1.039E+00 | 9.6368E-01 | -6.0424E-01 | 1.0318E-01 | 0 |
| 10 | -57.501 | -2.0526E-01 | 1.1234E-01 | 1.644E-02 | -1.1925E-01 | 9.0525E-02 | -2.1976E-02 | 0 |
| 11 | -3.4942 | -1.3677E-01 | 2.9691E-01 | -6.1498E-01 | 6.7701E-01 | -4.6067E-01 | 1.6705E-01 | -2.3683E-02 |
| 12 | -6.2664 | 3.6247E-02 | 8.2957E-02 | -7.8669E-02 | -4.5326E-03 | 2.1472E-02 | -7.089E-03 | 7.1848E-04 |
| 13 | -21.132 | -2.2606E-01 | 1.8307E-01 | -6.8512E-02 | 1.5253E-02 | -2.1561E-03 | 1.9077E-04 | -8.4505E-06 |
| 14 | -11.357 | -1.6036E-01 | 1.147E-01 | -6.1987E-02 | 2.0595E-02 | -4.1691E-03 | 4.786E-04 | -2.3547E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.92 | mm | 0.0554 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.99 | mm | 0.104 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.38 | mm | 0.155 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.17 | mm | 0.00936 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
