# Miniature camera lens, 4 elements, 4.86 mm, f/2.2

- lens: US9207365B2/example-7
- source: US9207365B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.2
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.86 mm at f/2.2,
with a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.12423 | 0.93458 | 1.5199 / 64.2 | element 1, asphere |
| 2 | 37.39501 | 0.16594 | air | asphere |
| 3 | 5.88465 | 0.50792 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 3.05524 | 0.83653 | air | asphere |
| 5 | -5.55943 | 0.80042 | 1.54413 / 55.98 | element 3, asphere |
| 6 | -1.48018 | 0.08598 | air | asphere |
| 7 | 21.83976 | 0.80006 | 1.53438 / 56.2 | element 4, asphere |
| 8 | 1.55264 | 1.1342 | air | asphere |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.01072644 | 1.838989E-02 | -1.120705E-02 | 1.85685E-03 | -2.42617E-03 | -4.6308E-04 | -3.4961E-04 |
| 2 | -1305.96793 | -6.279411E-02 | -1.763769E-02 | 1.544627E-02 | -4.09325E-03 | -5.9032E-04 | 0 |
| 3 | 3.03239511 | -6.908079E-02 | 1.037376E-02 | -3.496048E-02 | 5.621924E-02 | -2.629639E-02 | 4.12339E-03 |
| 4 | -0.35011579 | 2.05137E-03 | 5.50642E-03 | -9.17968E-03 | 6.04146E-03 | 7.23858E-03 | -3.46392E-03 |
| 5 | 12.18532886 | 6.123213E-02 | -1.934789E-02 | 1.421314E-02 | -5.7662E-03 | 3.1621E-04 | 2.3828E-04 |
| 6 | -5.21074495 | -2.290518E-02 | 1.943752E-02 | 1.71549E-03 | -1.40683E-03 | -2.655E-05 | 2.786E-05 |
| 7 | 81.83620738 | -7.469087E-02 | 7.77992E-03 | 4.16899E-03 | -1.54534E-03 | 1.9355E-04 | -6.48E-06 |
| 8 | -7.1805299 | -5.132788E-02 | 1.330203E-02 | -3.22747E-03 | 4.1323E-04 | -2.165E-05 | -6.8E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 30.6. It is the half angle: the full field of 61 degrees is usual for
  a telephone camera.
