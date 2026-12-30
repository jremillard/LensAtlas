# Miniature camera lens, 4 elements, 4.16 mm, f/2.4

- lens: US8531780B2/embodiment-4
- source: US8531780B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.4
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.16 mm at f/2.4, with a
half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.16472 | 0.991 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.0628 | 3.16 | air | asphere |
| 3 | 2.47419 | 1.036 | 1.544 / 55.9 | element 2, asphere |
| 4 | -7.0758 | 0.113 | air | asphere |
| 5 | infinity | 0.749 | air | stop |
| 6 | -22.2353 | 0.3 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.68078 | 0.133 | air | asphere |
| 8 | 8.9188 | 0.861 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.54761 | 3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.391 | 1.52435E-02 | -3.27144E-03 | 1.9416E-04 | -1.92003E-06 | -2.03381E-07 | 0 | 0 |
| 2 | -1.06464 | 3.21077E-02 | -7.48317E-04 | -1.855E-03 | 5.9805E-04 | -1.2638E-04 | 7.27083E-06 | 0 |
| 3 | -1.05501 | 1.41251E-02 | 4.03454E-03 | -1.35668E-03 | 1.20877E-03 | -6.1799E-04 | 2.4422E-04 | -3.06762E-05 |
| 4 | -1.80074 | 5.51501E-03 | 3.89984E-03 | -1.83982E-03 | 1.04995E-03 | -5.32376E-05 | -6.5362E-05 | 1.09514E-05 |
| 6 | -1 | -1.58683E-01 | 9.62742E-02 | -4.39444E-02 | 1.59901E-02 | -9.97343E-03 | 4.66106E-03 | -9.38111E-04 |
| 7 | -14.1452 | -7.71792E-02 | 4.05792E-02 | -1.84316E-03 | -5.69139E-03 | 2.02829E-03 | -3.64834E-05 | -7.14048E-05 |
| 8 | -1 | -3.67721E-03 | -1.4967E-02 | 1.89974E-02 | -5.41236E-03 | -7.05078E-04 | 6.49436E-04 | -9.96671E-05 |
| 9 | -0.523762 | 1.27882E-02 | 6.72717E-03 | -5.28583E-03 | 4.82473E-03 | -2.06127E-03 | 4.75093E-04 | -4.91615E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.037 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the four elements follow from the table to all digits, but the
  printed focal length of the whole lens is 0.4 to 0.9 % longer than the calculated one in
  embodiments 2 to 5 alike. The patent must mean something slightly different.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.142 mm and the patent prints 4.16. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
