# Miniature camera lens, 5 elements, 4.217 mm, f/1.68

- lens: US8908289B2/example-10
- source: US8908289B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.217
- f_number: 1.68
- half_field_deg: 27.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.217 mm at
f/1.68, with a half field of 27.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.0435 | 0.5 | 1.63 / 61 | element 1, asphere |
| 2 | 10.0035 | 0.2 | air | asphere |
| 3 | 1.9307 | 1.494 | 1.4714 / 76.6 | element 2, asphere |
| 4 | -3.9239 | 0.25 | air | asphere |
| 5 | infinity | 0.252 | air | stop |
| 6 | -2.4317 | 0.984 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -9.9502 | 0.362 | air | asphere |
| 8 | 1.5603 | 0.702 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 2.2143 | 0.55 | air | asphere |
| 10 | 1.7423 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.2596 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2 | 0 | 2.149502E-02 | 0 | -4.214317E-03 | 0 | 1.469815E-03 | 0 |
| 2 | -0.00000149999999999 | 0 | -4.804649E-03 | 0 | 1.125896E-02 | 0 | -2.504585E-03 | 0 |
| 3 | -0.92757836 | -3.552618E-03 | -4.147051E-02 | -4.156146E-03 | 1.233793E-02 | 4.576772E-03 | -1.499988E-02 | -2.895869E-03 |
| 4 | -1.000009 | -6.727301E-03 | -3.549669E-02 | -1.018737E-02 | 5.171926E-03 | 2.941031E-03 | -7.971867E-04 | -1.863023E-03 |
| 6 | -0.8392571 | 0 | -3.38374E-02 | 0 | 4.363461E-02 | 0 | -1.116101E-02 | 0 |
| 7 | -0.8464293 | 0 | -1.218655E-01 | 0 | 1.362438E-01 | 0 | -1.046258E-01 | 0 |
| 8 | -0.6068878 | 0 | -1.32251E-01 | 0 | 5.643289E-02 | 0 | -2.442652E-02 | 0 |
| 9 | -0.8700095 | 0 | -4.010819E-02 | 0 | 1.367051E-03 | 0 | 1.31565E-03 | 0 |
| 10 | -5.863556 | 0 | -1.165184E-01 | 0 | 2.285511E-02 | 0 | 2.963427E-03 | 0 |
| 11 | -4.277618 | 0 | -7.82924E-02 | 0 | 1.625818E-02 | 0 | -1.637891E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.711565E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -5.820203E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.371616E-02 | -1.328269E-03 | -1.068527E-02 | 4.729615E-04 | 4.083855E-03 | 2.996741E-04 | -9.587657E-04 |
| 4 | -1.738561E-03 | 1.772457E-03 | 1.159746E-03 | -4.567773E-04 | -1.235446E-03 | 5.94885E-04 | 0 |
| 6 | 5.79142E-03 | 0 | -3.515978E-03 | 0 | 3.728751E-03 | 0 | -2.055259E-03 |
| 7 | 6.880621E-02 | 0 | -2.820218E-02 | 0 | 6.064083E-03 | 0 | -4.319898E-04 |
| 8 | 4.079053E-03 | 0 | 2.697657E-04 | 0 | -1.575367E-04 | 0 | -4.205819E-06 |
| 9 | -8.187036E-04 | 0 | -3.835673E-04 | 0 | 2.20198E-04 | 0 | -3.450234E-05 |
| 10 | -1.293269E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 6.743558E-05 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.217 | mm | 0.0169 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
