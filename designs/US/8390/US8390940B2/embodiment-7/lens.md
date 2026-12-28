# Miniature camera lens, 6 elements, 2.73 mm, f/2.5

- lens: US8390940B2/embodiment-7
- source: US8390940B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.5
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.73 mm at f/2.5, with a
half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.18786 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 2 | -40.9606 | 0.08 | air | asphere |
| 3 | infinity | -0.03 | air | stop |
| 4 | 2.64246 | 0.18 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.30288 | 0.171 | air | asphere |
| 6 | 16.8484 | 0.273 | 1.544 / 55.9 | element 3, asphere |
| 7 | -17.4719 | 0.116 | air | asphere |
| 8 | -6.7685 | 0.242 | 1.633 / 23.4 | element 4, asphere |
| 9 | -19.2308 | 0.222 | air | asphere |
| 10 | -4.0602 | 0.443 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.66565 | 0.198 | air | asphere |
| 12 | -2.18563 | 0.22 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.94081 | 0.3 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.546349 | 3.05713E-02 | 2.26096E-02 | -1.23903E-01 | 2.5663E-01 | -3.40305E-01 | 0 | 0 |
| 2 | -90 | 1.07855E-01 | -1.50136E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -19.8018 | 1.14208E-01 | 8.19041E-02 | 0 | 0 | 0 | 0 | 0 |
| 5 | -4.76446 | 1.1068E-01 | 1.95196E-01 | 4.9003E-01 | -2.25502E+00 | 3.98115E+00 | 0 | 0 |
| 6 | -90 | -1.70694E-01 | -1.01089E-01 | -9.1542E-02 | -7.53512E-01 | 3.92659E-01 | 0 | 0 |
| 7 | 50 | -2.68926E-01 | -2.35734E-01 | 1.56508E-01 | -6.87952E-01 | -9.6109E-01 | 0 | 0 |
| 8 | 39.7062 | -4.64583E-01 | -4.28981E-01 | 4.857E-01 | 1.19032E-01 | -1.07431E+00 | 0 | 0 |
| 9 | 50 | -2.96083E-01 | -1.27969E-01 | -9.58955E-03 | 1.49976E-01 | 1.97644E-01 | 0 | 0 |
| 10 | 14.0335 | -6.47509E-02 | -1.5277E-01 | 1.56259E+00 | -5.42538E+00 | 8.98309E+00 | -7.68275E+00 | 2.65073E+00 |
| 11 | -3.3926 | -2.0627E-01 | 4.46517E-02 | 6.51562E-01 | -6.10527E-01 | -1.48836E-01 | 3.6687E-01 | -1.15432E-01 |
| 12 | -30.9637 | -5.06979E-01 | 7.267E-01 | -6.37662E-01 | 3.83099E-01 | -1.46422E-01 | 3.1437E-02 | -2.87205E-03 |
| 13 | -10.0397 | -3.04985E-01 | 3.50458E-01 | -3.16052E-01 | 1.79774E-01 | -6.43551E-02 | 1.29203E-02 | -1.09045E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.81 | mm | 0.126 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.63 | mm | 0.133 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
