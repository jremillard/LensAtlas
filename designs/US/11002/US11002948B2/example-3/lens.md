# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88

- lens: US11002948B2/example-3
- source: US11002948B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.88 to 2.88
- half_field_deg: 50 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 1 to
2.61 mm at f/1.88 to 2.88, with a half field of 50 to 23.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.88 | 50 | 3.3044 | 0.5797 | 0.2609 | 0.7009 | 0.6602 |
| 2 | 1.58 | 2.31 | 37.6 | 1.6694 | 0.3623 | 0.582 | 1.1534 | 0.6319 |
| 3 | 2.61 | 2.88 | 23.6 | 0.1739 | 0.3623 | 1.3659 | 1.3051 | 0.6822 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4336 | 0.2029 | 1.7433 / 49.32 | element 1 |
| 2 | 1.3263 | 1.2287 | air | asphere |
| 3 | -4.7042 | 0.2754 | 1.51742 / 52.2 | element 2 |
| 4 | -3.0199 | 0.1159 | 1.7433 / 49.32 | element 3 |
| 5 | 8.4897 | 0.029 | air | asphere |
| 6 | 4.768 | 0.3188 | 2.000694 / 25.46 | element 4 |
| 7 | -42.4081 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 1.9341 | 0.5072 | 1.6935 / 53.2 | element 5, asphere |
| 10 | -6.3173 | 0.029 | air | asphere |
| 11 | 2.5269 | 0.4058 | 1.497 / 81.73 | element 6 |
| 12 | -4.6473 | 0.087 | 1.58144 / 40.98 | element 7 |
| 13 | 1.3602 | 0.3286 | air |  |
| 14 | 4.7589 | 0.087 | 1.7552 / 27.57 | element 8 |
| 15 | 1.7894 | 0.4638 | 1.497 / 81.73 | element 9 |
| 16 | -2.3687 | 0 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -25.6245 | 0.087 | 1.622625 / 58.16 | element 10 |
| 19 | 2.7217 | d19 | air | asphere |
| 20 | 4.2815 | 0.5797 | 1.618 / 63.34 | element 11 |
| 21 | -4.4512 | d21 | air |  |
| 22 | infinity | 0.0681 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.1178 | air |  |
| 24 | infinity | 0.1014 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.1855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4752 | 8.14917E-04 | -5.45622E-04 | 5.50075E-04 | 0 |
| 5 | 0 | 3.9471E-03 | 1.29184E-03 | -8.11532E-04 | 2.44899E-04 |
| 9 | 0 | -1.45337E-02 | -1.29436E-03 | 2.10711E-03 | 0 |
| 10 | 0 | 1.84932E-02 | -1.58735E-03 | 2.46402E-03 | 0 |
| 19 | 0 | 2.86579E-02 | -1.48549E-02 | 1.82968E-02 | -1.35381E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 1.13313 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.0 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 1.10475 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 1.15505 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
