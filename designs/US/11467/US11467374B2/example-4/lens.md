# Wide-angle lens, 7 elements, 1.216 mm, f/2

- lens: US11467374B2/example-4
- source: US11467374B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.216
- f_number: 2
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
1.216 mm at f/2, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.4257 | 0.7931 | 1.7725 / 49.6 | element 1 |
| 2 | 4.998 | 2.0496 | air |  |
| 3 | 2.7767 | 0.6654 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 1.0417 | 2.7583 | air | asphere |
| 5 | -3.0608 | 1.4 | 1.65521 / 21.1 | element 3, asphere |
| 6 | -3.0125 | 1.0721 | air | asphere |
| 7 | infinity | 0.1218 | air | stop |
| 8 | 4.2813 | 2.2077 | 1.618 / 63.4 | element 4 |
| 9 | -3.8676 | 0.2527 | air |  |
| 10 | 846.4704 | 0.7 | 1.65521 / 21.1 | element 5, asphere |
| 11 | 1.8962 | 0.005 | 1.56732 / 42.8 | element 6, asphere |
| 12 | 1.8962 | 2.7119 | 1.53345 / 55.6 | element 7, asphere |
| 13 | -3.4527 | 1.3518 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.74811 | -8.53323E-03 | 6.55234E-04 | -1.82103E-05 | 2.10044E-07 | 0 | 0 |
| 4 | -1.42582 | 6.24694E-03 | 1.18284E-02 | -8.10744E-03 | 2.3376E-03 | -3.45134E-04 | 2.308E-05 |
| 5 | -1.61597 | -1.95256E-02 | -8.4153E-04 | 1.3281E-03 | -5.04871E-05 | -1.34352E-05 | 3.55871E-23 |
| 6 | -2.37539 | -1.28292E-02 | 2.36218E-03 | -4.38786E-05 | 1.48007E-05 | 2.89897E-06 | 3.5488E-23 |
| 10 | 172518 | 9.16918E-03 | -1.8693E-02 | 5.85384E-03 | -7.05353E-04 | -1.53803E-05 | 3.53833E-23 |
| 11 | -0.569689 | 1.23804E-01 | -8.141E-02 | 2.27141E-02 | -2.65199E-03 | 5.60579E-05 | 3.68688E-23 |
| 12 | -0.569689 | 1.23804E-01 | -8.141E-02 | 2.27141E-02 | -2.65199E-03 | 5.60579E-05 | 3.68688E-23 |
| 13 | -18.7833 | -3.04586E-02 | 7.26711E-03 | -1.02491E-03 | 6.84402E-05 | 5.1776E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2157 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 of surface 3: the file had the value of surface 4. The patent prints 0.
