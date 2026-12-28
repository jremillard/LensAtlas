# Miniature camera lens, 6 elements, 5.71 mm, f/2.32

- lens: US10495850B2/embodiment-7
- source: US10495850B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.71
- f_number: 2.32
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.71 mm at f/2.32, with a half field of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.936 | 0.6 | 1.839 / 23.9 | element 1, asphere |
| 2 | 3.744 | 2.347 | air | asphere |
| 3 | 5.449 | 1.494 | 1.694 / 56.3 | element 2, asphere |
| 4 | -6.132 | 0.283 | air | asphere |
| 5 | infinity | 0.152 | air | stop |
| 6 | 5.156 | 0.456 | 1.566 / 37.4 | element 3, asphere |
| 7 | 1.978 | 0.234 | air | asphere |
| 8 | 5.905 | 1.784 | 1.544 / 56 | element 4, asphere |
| 9 | -2.599 | 0.04 | air | asphere |
| 10 | -40.373 | 0.662 | 1.614 / 26 | element 5, asphere |
| 11 | 5.126 | 1.13 | air | asphere |
| 12 | 23.413 | 0.566 | 1.511 / 56.8 | element 6, asphere |
| 13 | 3.034 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.30873 | -1.6804E-04 | -1.4685E-05 | -4.7906E-06 | 0 | 0 | 0 | 0 |
| 2 | 0.16272 | 4.2417E-04 | 5.6528E-05 | -3.937E-06 | 0 | 0 | 0 | 0 |
| 3 | 0.28456 | 4.2158E-04 | 1.3202E-04 | -1.8558E-05 | 0 | 0 | 0 | 0 |
| 4 | -11.583 | 3.7081E-03 | -1.1767E-03 | 1.1151E-04 | 0 | 0 | 0 | 0 |
| 6 | 0.49471 | -3.9048E-02 | 8.8996E-03 | -2.474E-03 | 0 | 0 | 0 | 0 |
| 7 | -0.9981 | -5.3644E-02 | 2.0374E-02 | -8.7488E-03 | 3.1796E-03 | -6.3838E-04 | 0 | 0 |
| 8 | -33.861 | 2.6768E-02 | -5.5869E-03 | 4.5386E-04 | 1.2372E-03 | -3.6123E-04 | 0 | 0 |
| 9 | -1.1577 | 9.9872E-03 | -1.0687E-02 | 3.9359E-03 | -3.6139E-04 | -1.0866E-04 | 3.3408E-05 | 0 |
| 10 | 90 | -2.2222E-02 | -2.4762E-03 | -1.2017E-03 | 1.3156E-03 | -3.2176E-04 | 1.7599E-05 | 0 |
| 11 | -0.35741 | -3.0677E-02 | 1.0154E-02 | -5.086E-03 | 1.9355E-03 | -4.151E-04 | 4.724E-05 | -2.219E-06 |
| 12 | -87.421 | -7.3375E-02 | 2.1574E-02 | -5.6926E-03 | 1.1398E-03 | -2.0568E-04 | 2.8039E-05 | -1.5613E-06 |
| 13 | -11.387 | -3.5478E-02 | 8.8542E-03 | -1.7851E-03 | 2.3035E-04 | -1.9006E-05 | 9.5408E-07 | -2.2105E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.71 | mm | 0.0228 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24 | mm | 0.192 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.89 | mm | 0.0551 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
