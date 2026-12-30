# Zoom lens, 13 elements, 5.93 to 58.25 mm, f/3.33 to 5.18

- lens: US7630142B2/example-5
- source: US7630142B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 58.25
- f_number: 3.33 to 5.18
- half_field_deg: 32.025 to 3.535
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 5.93 to
58.25 mm at f/3.33 to 5.18. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 3.33 | 32.025 | 0.52 | 13.77 | 8.65 | 0.61 | 3.8 | 8.71 |
| 2 | 18.63 | 3.78 | 10.69 | 10.75 | 3.68 | 1.17 | 4.1 | 5.21 | 11.28 |
| 3 | 58.25 | 5.18 | 3.535 | 17.93 | 0.51 | 0.99 | 7.05 | 11.91 | 1.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10000 | 1.22 | 1.84666 / 23.78 | element 1 |
| 2 | 54.315 | 2.28 | 1.48749 / 70.23 | element 2 |
| 3 | -168.262 | 0.15 | air |  |
| 4 | 17.458 | 3.92 | 1.51633 / 64.14 | element 3, asphere |
| 5 | -80.401 | d5 | air | asphere |
| 6 | -41.373 | 0.85 | 1.7432 / 49.34 | element 4 |
| 7 | 5.913 | 2.74 | air | asphere |
| 8 | -18.988 | 0.63 | 1.6968 / 55.53 | element 5 |
| 9 | -2001.711 | 1.44 | 1.92286 / 20.88 | element 6 |
| 10 | -32.133 | d10 | air |  |
| 11 | infinity | 0.98 | air | stop |
| 12 | 119.255 | 1.27 | 1.6668 / 33.05 | element 7 |
| 13 | -37.684 | 11 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 11.075 | 4.48 | 1.497 / 81.61 | element 8, asphere |
| 16 | -12.821 | 0.15 | air | asphere |
| 17 | -48.898 | 0.75 | 1.883 / 40.76 | element 9 |
| 18 | 22.8 | 1.79 | 1.6727 / 32.1 | element 10 |
| 19 | -1864.706 | d19 | air |  |
| 20 | 14.504 | 3.12 | 1.497 / 81.61 | element 11 |
| 21 | -24.9 | 0.7 | 1.90366 / 31.31 | element 12 |
| 22 | 12.079 | d22 | air |  |
| 23 | 20.827 | 2.71 | 1.58313 / 59.46 | element 13 |
| 24 | -21.022 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.76939E-05 | 1.02257E-07 | -4.28415E-10 | -2.96963E-11 |
| 5 | 0 | 3.87596E-06 | 3.06743E-07 | -5.34413E-09 | 5.29943E-12 |
| 7 | 0 | -6.92555E-04 | -3.29478E-06 | -2.53249E-09 | -2.34006E-08 |
| 15 | 0 | -1.30651E-04 | 1.26048E-06 | -2.17108E-08 | -8.42116E-13 |
| 16 | 0 | 1.23948E-04 | 1.55067E-06 | -1.91419E-08 | 2.70402E-12 |
| 24 | 0 | 1.03984E-04 | -5.6043E-07 | -1.90947E-08 | 4.68567E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 18.63 | mm | 0.0745 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 58.25 | mm | 0.233 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
