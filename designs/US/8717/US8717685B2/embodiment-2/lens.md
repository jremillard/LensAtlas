# Miniature camera lens, 6 elements, 3.45 mm, f/2.1

- lens: US8717685B2/embodiment-2
- source: US8717685B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 2.1
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.45 mm at f/2.1, with a half field of
39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.019 | 0.445 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.587 | 0.059 | air | asphere |
| 3 | infinity | 0.043 | air | stop |
| 4 | 1.717 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.302 | 0.299 | air | asphere |
| 6 | 10.648 | 0.722 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.748 | 0.162 | air | asphere |
| 8 | -1.004 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.794 | 0.084 | air | asphere |
| 10 | 1.275 | 0.28 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.239 | 0.696 | air | asphere |
| 12 | 2.404 | 0.369 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.264 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.67117 | 4.0593E-03 | 5.0635E-03 | -1.6436E-02 | 2.9065E-02 | -2.0661E-02 | 0 | 0 |
| 2 | -1 | -1.0542E-01 | 3.5303E-01 | -5.2629E-01 | 3.7831E-01 | -1.1722E-01 | 0 | 0 |
| 4 | -14.632 | -2.8718E-02 | 3.9503E-02 | -6.8649E-02 | -2.8766E-03 | -3.2004E-02 | 0 | 0 |
| 5 | -6.0262 | -3.602E-02 | 1.9326E-02 | -9.385E-03 | -7.3532E-02 | 2.0368E-02 | 2.0323E-02 | 0 |
| 6 | -9.4558 | -5.51E-02 | 1.9441E-02 | -4.1597E-02 | -4.9705E-02 | 7.2803E-02 | -1.3374E-02 | 0 |
| 7 | -23.981 | -1.6167E-01 | -6.7276E-02 | 3.8083E-02 | 7.9446E-02 | -7.9101E-02 | 1.5821E-02 | 0 |
| 8 | -5.7417 | -1.1758E-01 | -2.51E-01 | 7.5342E-01 | -6.5156E-01 | 2.6873E-01 | -5.0225E-02 | 0 |
| 9 | -0.49988 | -6.9721E-02 | -1.8216E-03 | 2.6259E-01 | -2.3476E-01 | 8.8601E-02 | -1.1916E-02 | 0 |
| 10 | -7.9072 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 0.23493 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -15.488 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.7294 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
