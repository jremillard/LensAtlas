# Miniature camera lens, 5 elements, 3.606 mm

- lens: US9746642B2/embodiment-7
- source: US9746642B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.606
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 3.606 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.7101 | 0.61 | 1.5441 / 56 | element 1, asphere |
| 3 | -6.5804 | 0.088 | air | asphere |
| 4 | infinity | 0.22 | 1.6504 / 21.5 | element 2 |
| 5 | 3.5416 | 0.3034 | air | asphere |
| 6 | -6.8051 | 0.4288 | 1.5441 / 56 | element 3, asphere |
| 7 | -2.9375 | 0.2539 | air | asphere |
| 8 | -1.4302 | 0.35 | 1.6504 / 21.5 | element 4, asphere |
| 9 | -1.9394 | 0.2541 | air | asphere |
| 10 | 1.619 | 0.8446 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.181 | 0.2921 | air | asphere |
| 12 | infinity | 0.11 | 1.5168 / 64 |  |
| 13 | infinity | 0.671 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.65656 | -1.4216E-02 | -1.3117E-02 | -1.0406E-01 | 1.3064E-01 | -1.1252E-01 | -6.681E-02 |
| 3 | 13.506 | -2.2038E-02 | -1.0923E-01 | 3.7304E-02 | 2.4526E-02 | -1.1869E-01 | 4.9041E-02 |
| 5 | -36.723 | 5.9024E-02 | -4.3148E-03 | 1.6533E-02 | 8.4864E-03 | -1.1901E-01 | -9.1351E-03 |
| 6 | 57.774 | -1.179E-01 | -3.8648E-02 | 2.8642E-01 | 3.9531E-02 | -1.7815E-01 | -3.6855E-02 |
| 7 | -59.51 | -1.7415E-01 | 1.1895E-02 | 1.0577E-01 | -1.5155E-02 | 5.1844E-02 | -4.0371E-02 |
| 8 | -15.464 | -1.4454E-02 | -1.0705E-01 | 2.8055E-02 | 1.1982E-02 | -4.9114E-03 | -1.8938E-02 |
| 9 | 0.86647 | 1.4232E-01 | -1.1035E-01 | 6.1104E-02 | -4.6313E-03 | -1.3934E-02 | 6.473E-03 |
| 10 | -12.956 | -1.3007E-01 | 2.0891E-02 | 5.2845E-03 | -9.7651E-04 | -1.4211E-04 | 2.6061E-05 |
| 11 | -5.5627 | -6.422E-02 | 1.8708E-02 | -4.9574E-03 | 8.7684E-04 | -9.6436E-05 | 4.9518E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.606 | mm | 0.0144 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
