# Miniature camera lens, 6 elements, 3.77 mm, f/2.15

- lens: US10241305B2/embodiment-3
- source: US10241305B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.77 mm at f/2.15, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.446 | 0.625 | 1.545 / 56 | element 1, asphere |
| 2 | 3.79 | 0.07 | air | asphere |
| 3 | infinity | 0.098 | air | stop |
| 4 | 2.879 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.974 | 0.268 | air | asphere |
| 6 | 15.092 | 0.501 | 1.545 / 56 | element 3, asphere |
| 7 | -2.034 | 0.059 | air | asphere |
| 8 | -1.809 | 0.32 | 1.66 / 20.4 | element 4, asphere |
| 9 | -5.539 | 0.291 | air | asphere |
| 10 | 6.764 | 0.485 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.554 | 0.23 | air | asphere |
| 12 | 95.626 | 0.32 | 1.566 / 37.4 | element 6, asphere |
| 13 | 1.202 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.48952 | -1.4836E-02 | -4.0979E-03 | 9.169E-03 | -2.1859E-02 | 2.105E-02 | -6.8207E-03 | 0 |
| 2 | -4.8411 | -7.5114E-02 | 8.1397E-02 | -1.9825E-02 | 5.3689E-03 | -2.8356E-02 | 1.4325E-02 | 0 |
| 4 | -52.538 | -2.8102E-02 | -4.2481E-01 | 1.2271E+00 | -1.6118E+00 | 9.8794E-01 | -2.5707E-01 | 0 |
| 5 | -15.108 | 4.5751E-02 | -3.0403E-01 | 1.0745E+00 | -1.5116E+00 | 1.0787E+00 | -3.0285E-01 | 0 |
| 6 | 48.644 | -3.5746E-02 | -7.1675E-02 | -5.7011E-02 | 2.4414E-01 | -2.2649E-01 | 9.4615E-02 | 0 |
| 7 | -1.8102 | 2.1881E-01 | -8.326E-01 | 1.2748E+00 | -9.4349E-01 | 3.143E-01 | -2.7514E-02 | 0 |
| 8 | -1.3367 | 2.1099E-01 | -7.8154E-01 | 1.4454E+00 | -1.064E+00 | 2.0572E-01 | 1.2284E-01 | -5.1565E-02 |
| 9 | 2.1588 | -6.4915E-02 | -2.4568E-01 | 6.8112E-01 | -7.6323E-01 | 4.9388E-01 | -1.7162E-01 | 2.4045E-02 |
| 10 | -1.6811 | 3.3292E-02 | -2.8297E-01 | 1.8017E-01 | 9.2005E-03 | -8.4066E-02 | 4.5267E-02 | -7.4986E-03 |
| 11 | -19.323 | 1.9122E-01 | -4.7136E-01 | 3.9297E-01 | -1.9447E-01 | 6.441E-02 | -1.2947E-02 | 1.1459E-03 |
| 12 | -1 | -2.7409E-01 | -7.5266E-02 | 1.9959E-01 | -1.0147E-01 | 2.463E-02 | -3.0197E-03 | 1.515E-04 |
| 13 | -7.1479 | -2.2351E-01 | 1.3714E-01 | -5.3463E-02 | 1.3317E-02 | -2.1593E-03 | 2.0527E-04 | -8.2941E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.53 | mm | 0.0842 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
