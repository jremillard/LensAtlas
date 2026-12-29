# Zoom lens, 16 elements, 7.26 to 74.744 mm, f/2.8 to 3.5

- lens: US6825989B2/example-23
- source: US6825989B2
- example: Example 23, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.26 to 74.744
- f_number: 2.8 to 3.5
- half_field_deg: 40.41 to 4.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.26 to 74.744 mm at f/2.8 to 3.5, with a half field of 40.41 to 4.46
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.25982 | 2.8 | 40.41 | 1.59627 | 44.75692 | 17.39564 | 1.58062 | 9.55837 | 4.66609 |
| 2 | 23.2991 | 3.5 | 14.08 | 31.97645 | 12.18599 | 8.62546 | 11.29335 | 6.833 | 6.44892 |
| 3 | 74.74396 | 3.5 | 4.46 | 59.2244 | 2.03777 | 1.04694 | 21.65579 | 4.68713 | 5.81086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.4727 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 73.3708 | 0.2 | air |  |
| 3 | 76.1454 | 6.537 | 1.497 / 81.54 | element 2 |
| 4 | 2489.4366 | 0.2 | air |  |
| 5 | 67.2263 | 5.171 | 1.6968 / 55.53 | element 3 |
| 6 | 274.6988 | d6 | air |  |
| 7 | 714.7087 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 16.1327 | 8.777 | air |  |
| 9 | -81.5087 | 1.5 | 1.6935 / 53.2 | element 5, asphere |
| 10 | -1305.7058 | 4.0368 | air |  |
| 11 | -20.2734 | 1.179 | 1.48749 / 70.23 | element 6 |
| 12 | -62.9405 | 4.8993 | 1.84666 / 23.78 | element 7 |
| 13 | -30.8273 | d13 | air |  |
| 14 | -15.4268 | 1.3 | 1.7725 / 49.6 | element 8 |
| 15 | -18.4448 | 1.1025 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 25.1535 | 5.5136 | 1.497 / 81.54 | element 9, asphere |
| 18 | -55.2846 | 1.5487 | air |  |
| 19 | 64.5304 | 1.101 | 1.8061 / 40.92 | element 10 |
| 20 | 18.9507 | 5.1163 | 1.497 / 81.54 | element 11 |
| 21 | -43.1776 | d21 | air |  |
| 22 | -77.9341 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 13.4277 | 3.485 | 1.84666 / 23.78 | element 13 |
| 24 | 17.9962 | d24 | air |  |
| 25 | 21.5792 | 4.5936 | 1.497 / 81.54 | element 14, asphere |
| 26 | -34.1855 | 0.15 | air |  |
| 27 | 300.7621 | 4.4791 | 1.618 / 63.33 | element 15 |
| 28 | -17.4341 | 1 | 1.84666 / 23.78 | element 16 |
| 29 | -75.6852 | d29 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 35 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.8629E-05 | 6.9168E-08 | -2.7327E-10 | 1.2121E-12 |
| 17 | 0 | -1.6089E-05 | -2.0073E-08 | 3.8142E-10 | -2.1082E-12 |
| 25 | 0 | -1.5463E-05 | -2.6231E-08 | 2.4043E-10 | -9.6547E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.25982 | mm | 0.029 | printed | lens table of Example 23 in text.md |
| f_2 | focal length | position 2 | 23.2991 | mm | 0.0932 | printed | lens table of Example 23 in text.md |
| f_3 | focal length | position 3 | 74.74396 | mm | 0.299 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
