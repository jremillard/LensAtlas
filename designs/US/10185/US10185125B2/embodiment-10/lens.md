# Miniature camera lens, 5 elements, 3.12 mm, f/1.95

- lens: US10185125B2/embodiment-10
- source: US10185125B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 1.95
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.12 mm at f/1.95, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 1.55 | 0.569 | 1.544 / 56 | element 1, asphere |
| 3 | 2.668 | 0.115 | air | asphere |
| 4 | 3.455 | 0.481 | 1.544 / 56 | element 2, asphere |
| 5 | -3.458 | 0.082 | air | asphere |
| 6 | -3.321 | 0.231 | 1.671 / 19.3 | element 3, asphere |
| 7 | -100 | -0.044 | air | asphere |
| 8 | infinity | 0.322 | air |  |
| 9 | 56.284 | 0.767 | 1.633 / 23.4 | element 4, asphere |
| 10 | -1.642 | 0.147 | air | asphere |
| 11 | 6.792 | 0.363 | 1.603 / 28.5 | element 5, asphere |
| 12 | 0.912 | 0.6 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.7248 | -1.1793E-01 | 4.972E-02 | -5.9165E-01 | 1.0072E+00 | -1.0589E+00 | 2.8286E-01 | 0 |
| 3 | -2.8496 | -1.1195E-01 | -3.5672E-01 | 4.4756E-01 | -1.0106E+00 | 1.1408E+00 | 0 | 0 |
| 4 | -0.0000049881 | -1.4103E-01 | -3.0157E-01 | 2.0672E-01 | -1.544E+00 | 3.5378E+00 | -1.8582E+00 | 0 |
| 5 | 1.3038 | -5.9051E-01 | 1.1824E+00 | -1.6096E+00 | 9.5199E-01 | -1.6358E-01 | 0 | 0 |
| 6 | 12.09 | -8.9503E-01 | 2.6658E+00 | -3.7009E+00 | 3.0181E+00 | -2.5089E+00 | 1.5939E+00 | 0 |
| 7 | -36.637 | -5.4661E-01 | 1.3805E+00 | -1.8577E+00 | 1.4061E+00 | -9.648E-01 | 4.6601E-01 | 0 |
| 9 | -59.003 | -1.0764E-01 | 1.0212E-01 | -1.3544E+00 | 4.162E+00 | -6.5868E+00 | 5.2298E+00 | -1.8236E+00 |
| 10 | -5.5101 | 9.8234E-02 | -5.2315E-01 | 5.3408E-01 | -3.265E-01 | 2.4696E-01 | -2.051E-01 | 6.6802E-02 |
| 11 | -82.139 | -5.9732E-01 | 5.4083E-01 | -1.5172E+00 | 2.72E+00 | -2.3865E+00 | 1.0037E+00 | -1.6129E-01 |
| 12 | -5.8795 | -2.7345E-01 | 1.8544E-01 | -7.646E-02 | 1.8371E-02 | -2.2332E-03 | 5.3658E-05 | 9.5359E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.26 | mm | 0.0261 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
