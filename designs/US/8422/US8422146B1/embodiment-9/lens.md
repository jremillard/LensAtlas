# Miniature camera lens, 4 elements, 3 mm, f/2.9

- lens: US8422146B1/embodiment-9
- source: US8422146B1
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.9
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 3 mm at f/2.9, with a half field of 36.2
degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.71421 | 0.447 | 1.534 / 55.1 | element 1, asphere |
| 2 | 23.5901 | 0.113 | air | asphere |
| 3 | infinity | 0.361 | air | stop |
| 4 | -7.9816 | 0.22 | 1.632 / 23.4 | element 2, asphere |
| 5 | 89.2857 | 0.222 | air | asphere |
| 6 | -2.10182 | 0.886 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.61843 | 0.07 | air | asphere |
| 8 | -56.3507 | 0.495 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.80235 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -16.75 | 4.06679E-01 | -9.39691E-01 | 1.95701E+00 | -2.86559E+00 | 2.16301E+00 | -6.95309E-01 |
| 2 | 0.000000000000401457 | -5.41579E-02 | 2.08955E-01 | -1.36626E+00 | 3.57261E+00 | -5.51157E+00 | 3.83006E+00 |
| 4 | -11.2585 | -9.6014E-02 | 7.88299E-01 | -9.93631E+00 | 4.28131E+01 | -8.90764E+01 | 7.19229E+01 |
| 5 | -18.325 | 1.18699E-01 | -5.17565E-01 | 2.29866E+00 | -7.96612E+00 | 1.32579E+01 | -8.5139E+00 |
| 6 | 4.7599 | 1.07454E-01 | 3.10808E-01 | -1.28794E+00 | 5.23062E+00 | -8.04803E+00 | 4.50703E+00 |
| 7 | -3.85125 | -5.63938E-01 | 1.05803E+00 | -1.49946E+00 | 1.25505E+00 | -3.0998E-01 | -4.83333E-02 |
| 8 | -17.732 | -1.24265E-01 | 3.85548E-02 | 3.49505E-02 | -2.49312E-02 | 6.00269E-03 | -5.64428E-04 |
| 9 | -7.1963 | -1.41191E-01 | 8.05677E-02 | -3.52851E-02 | 9.05579E-03 | -1.12009E-03 | 3.64813E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.58 | mm | 0.0926 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.49 | mm | 0.0119 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
