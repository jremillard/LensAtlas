# Miniature camera lens, 6 elements, 3.17 mm, f/2.35

- lens: US8643957B2/embodiment-10
- source: US8643957B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.35
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.17 mm at f/2.35, with a half field of
41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 2.213 | 0.446 | 1.592 / 68.4 | element 1, asphere |
| 3 | 22.98 | 0.102 | air | asphere |
| 4 | 21.427 | 0.211 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.214 | 0.169 | air | asphere |
| 6 | 3.675 | 0.46 | 1.544 / 55.9 | element 3, asphere |
| 7 | -24.449 | 0.341 | air | asphere |
| 8 | -0.851 | 0.21 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.484 | 0.05 | air | asphere |
| 10 | 5.831 | 0.784 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.986 | 0.089 | air | asphere |
| 12 | 2.769 | 0.427 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.714 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.4853 | -4.9313E-03 | 2.5854E-01 | -1.1337E+00 | 1.1155E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | 1 | -4.8992E-02 | -3.5328E-02 | 3.7721E-01 | -1.2611E+00 | 6.6948E-01 | -3.4242E-01 |
| 4 | -1 | -1.5686E-01 | 5.4703E-01 | -1.1783E+00 | 1.0907E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -1 | -2.6283E-01 | 3.7025E-01 | -2.8678E-01 | -4.0089E-03 | -2.7815E-01 | 1.1117E-01 |
| 6 | -15.765 | -1.9495E-01 | -3.0758E-02 | 9.4516E-02 | -1.3927E-01 | -1.1048E-01 | 1.2588E-01 |
| 7 | 1 | -4.3621E-02 | -1.7021E-01 | 4.4012E-02 | -3.7349E-03 | 3.3075E-03 | 2.3096E-03 |
| 8 | -1.7609 | 3.5885E-01 | -8.8143E-01 | 1.1285E+00 | -9.2893E-01 | 5.9303E-01 | -1.9935E-01 |
| 9 | -2.9553 | 1.3545E-01 | -2.7205E-01 | 3.32E-01 | -2.4243E-01 | 1.3011E-01 | -3.2696E-02 |
| 10 | 1 | -1.5805E-01 | 1.621E-01 | -9.5007E-02 | 1.4739E-02 | 8.9022E-04 | -2.2411E-04 |
| 11 | -5.5602 | -7.3743E-02 | -9.0893E-03 | 1.0503E-01 | -8.5651E-02 | 2.6146E-02 | -2.6353E-03 |
| 12 | -29.482 | -1.367E-01 | 3.4528E-02 | -5.888E-03 | 6.6908E-04 | 2.1345E-04 | -4.6476E-05 |
| 13 | -4.6878 | -7.9511E-02 | 2.4007E-02 | -6.2868E-03 | 1.1006E-03 | -1.2191E-04 | 6.0132E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
