# Miniature camera lens, 5 elements, 3.67 mm, f/2.3

- lens: US8736978B2/embodiment-10
- source: US8736978B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.3
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.67 mm at f/2.3,
with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.705 | 0.456 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.129 | 0.143 | air | asphere |
| 4 | 6.571 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.082 | 0.25 | air | asphere |
| 6 | 3.372 | 0.453 | 1.544 / 55.9 | element 3, asphere |
| 7 | 24.498 | 0.506 | air | asphere |
| 8 | -2.81 | 0.694 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.794 | 0.23 | air | asphere |
| 10 | -5.637 | 0.328 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.059 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.40468 | -2.7068E-02 | 6.2377E-02 | -1.989E-01 | 2.7472E-01 | -1.7191E-01 | -2.8832E-02 |
| 3 | -1 | -1.1952E-01 | 3.2896E-01 | -4.5378E-01 | 7.1794E-02 | 2.1453E-01 | -1.6955E-01 |
| 4 | -49.702 | -3.0175E-01 | 9.3511E-01 | -1.4583E+00 | 1.0298E+00 | -3.3298E-01 | 4.0319E-02 |
| 5 | -3.7352 | -2.8232E-01 | 8.3812E-01 | -1.0903E+00 | 6.7605E-01 | -1.6823E-01 | 1.6355E-02 |
| 6 | -38.491 | -9.7542E-02 | 5.8127E-02 | -9.1393E-02 | 1.5705E-01 | -1.8998E-01 | 7.3006E-02 |
| 7 | -1 | -1.2552E-01 | 1.0985E-01 | -2.9022E-01 | 3.5344E-01 | -2.5672E-01 | 7.065E-02 |
| 8 | -1.0665 | -1.1784E-01 | 1.3087E-01 | -1.4567E-01 | 1.0782E-01 | -6.348E-02 | 1.2316E-02 |
| 9 | -3.1447 | -1.2714E-01 | 8.1474E-02 | -3.0397E-02 | 1.3963E-02 | -5.1897E-04 | -8.0506E-04 |
| 10 | -88.362 | -7.0998E-02 | 5.4265E-03 | 3.5183E-03 | -1.5988E-04 | -9.2967E-05 | 6.0446E-06 |
| 11 | -7.7358 | -8.915E-02 | 3.4976E-02 | -1.2145E-02 | 2.7162E-03 | -3.4575E-04 | 1.8442E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
