# Miniature camera lens, 5 elements, 4.07 mm, f/2.5

- lens: US8804253B2/embodiment-4
- source: US8804253B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 2.5
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 4.07 mm at f/2.5, with a half field of 34.5
degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.134 | air | stop |
| 2 | 1.71376 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | -24.5474 | 0.1 | air | asphere |
| 4 | -3.2464 | 0.255 | 1.634 / 23.8 | element 2, asphere |
| 5 | -15.8048 | 0.124 | air | asphere |
| 6 | 3.0032 | 0.334 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.53954 | 0.619 | air | asphere |
| 8 | 15.674 | 0.577 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.7654 | 0.454 | air | asphere |
| 10 | 4.5705 | 0.691 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.47804 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.548198 | -7.26917E-03 | -2.01383E-02 | -4.98978E-02 | 5.18816E-02 | -8.0986E-02 | 0 |
| 3 | -1 | -4.88649E-02 | -5.29343E-02 | -5.97358E-02 | 1.12644E-01 | -8.97977E-02 | 0 |
| 4 | -5.86979 | 1.80277E-01 | -1.91219E-01 | 1.77025E-01 | -9.84851E-02 | 2.30669E-02 | 0 |
| 5 | -1 | 1.43262E-01 | -9.74449E-03 | -1.93519E-02 | -5.18966E-03 | -3.22061E-02 | 0 |
| 6 | -1.62681 | -2.33951E-01 | 1.90369E-01 | -1.99128E-01 | 1.37148E-01 | -5.29703E-02 | 0 |
| 7 | -8.20615 | -1.16002E-01 | 4.52361E-02 | 2.67286E-02 | -5.31356E-02 | 2.78312E-02 | 9.75389E-03 |
| 8 | -1 | 2.09601E-03 | -2.14914E-03 | -8.05227E-02 | 1.0812E-01 | -6.25864E-02 | 1.32587E-02 |
| 9 | -0.884594 | -2.83974E-02 | -4.42188E-03 | 1.59642E-03 | 6.86182E-03 | -2.88267E-03 | 3.46527E-04 |
| 10 | -1 | -2.50198E-01 | 2.3028E-02 | 2.24579E-02 | -5.43873E-03 | 2.21535E-04 | 1.25201E-05 |
| 11 | -3.44593 | -1.52587E-01 | 6.78515E-02 | -2.36587E-02 | 5.19056E-03 | -6.32614E-04 | 3.19528E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.01 | mm | 0.288 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.64 | mm | 0.0451 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
