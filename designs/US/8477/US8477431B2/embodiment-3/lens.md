# Miniature camera lens, 6 elements, 3.8 mm, f/3

- lens: US8477431B2/embodiment-3
- source: US8477431B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 3
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/3, with a
half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.53366 | 0.467 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.9135 | 0.142 | air | asphere |
| 3 | 2.4803 | 0.334 | 1.53 / 55.8 | element 2, asphere |
| 4 | 27.2086 | 0.01 | air | asphere |
| 5 | infinity | 0.15 | air | stop |
| 6 | -5.261 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.8645 | 0.154 | air | asphere |
| 8 | -55.8645 | 0.549 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.93977 | 0.661 | air | asphere |
| 10 | -1.53992 | 0.491 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.84086 | 0.118 | air | asphere |
| 12 | -53.8826 | 0.619 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.0563 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -24.7599 | 1.88877E-01 | -1.69231E-01 | 1.67162E-01 | -9.34924E-02 | 4.98912E-02 | -2.52553E-02 |
| 2 | -1 | -2.82714E-02 | 2.05017E-02 | 3.68193E-03 | 1.99669E-01 | -5.62962E-01 | 3.20589E-01 |
| 3 | -9.77047 | -4.95761E-02 | -1.52095E-01 | 4.07387E-01 | -1.20493E+00 | 1.41232E+00 | -6.99005E-01 |
| 4 | -1 | -1.21831E-01 | -1.52241E-01 | 3.39318E-01 | -6.13651E-01 | 4.54029E-01 | -1.16216E-01 |
| 6 | -1 | -1.46343E-01 | -5.59075E-02 | 2.9009E-01 | -5.85972E-01 | 3.50501E-01 | 0 |
| 7 | 40.7728 | -1.33106E-01 | -2.47843E-02 | 7.79486E-02 | -1.78171E-01 | 8.01383E-03 | 0 |
| 8 | -50 | -7.3225E-02 | 5.03644E-02 | -1.95341E-01 | 2.68695E-01 | -2.22164E-01 | 4.97004E-02 |
| 9 | 0.362201 | -3.57458E-02 | 6.98321E-04 | -1.30825E-02 | -7.60589E-03 | 0 | 0 |
| 10 | 0.265246 | 4.63023E-02 | 4.33753E-03 | -3.39695E-04 | 1.76736E-03 | 0 | 0 |
| 11 | -3.42114 | -1.39994E-01 | 1.54297E-01 | -1.34052E-01 | 7.02831E-02 | -1.42688E-02 | 8.22794E-04 |
| 12 | -1 | -6.74725E-02 | -1.63034E-02 | 8.25661E-03 | -1.26954E-03 | -8.52798E-06 | 9.16729E-05 |
| 13 | -7.19617 | -7.04709E-02 | 2.30152E-02 | -8.04958E-03 | 1.59891E-03 | -1.79357E-04 | 8.32491E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0082 mm, and at least 0.0096 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
