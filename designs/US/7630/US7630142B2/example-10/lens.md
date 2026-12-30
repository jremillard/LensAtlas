# Zoom lens, 13 elements, 5.45 to 52.65 mm, f/3.45 to 4.99

- lens: US7630142B2/example-10
- source: US7630142B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.45 to 52.65
- f_number: 3.45 to 4.99
- half_field_deg: 35.7 to 3.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 7 aspheric surfaces. The focal length is 5.45 to
52.65 mm at f/3.45 to 4.99. The table gives 3 positions.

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
| 1 | 5.45 | 3.45 | 35.7 | 0.51 | 14.78 | 8.04 | 1.38 | 3.93 | 8.25 |
| 2 | 16.62 | 3.9 | 12.035 | 9.94 | 5.07 | 1 | 4.23 | 4.95 | 11.41 |
| 3 | 52.65 | 4.99 | 3.96 | 16.76 | 1.03 | 0.94 | 8.75 | 9.98 | 1.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 653.204 | 1.22 | 1.84666 / 23.78 | element 1 |
| 2 | 45.09 | 2.75 | 1.48749 / 70.23 | element 2 |
| 3 | -1318.53 | 0.15 | air |  |
| 4 | 17.489 | 3.89 | 1.58913 / 61.28 | element 3, asphere |
| 5 | -89.343 | d5 | air | asphere |
| 6 | -69.566 | 0.85 | 1.7432 / 49.34 | element 4 |
| 7 | 5.831 | 3.24 | air | asphere |
| 8 | -17.167 | 0.65 | 1.72916 / 54.68 | element 5 |
| 9 | 36.171 | 1.67 | 1.92286 / 20.88 | element 6 |
| 10 | -70.564 | d10 | air |  |
| 11 | infinity | 0.99 | air | stop |
| 12 | 270.431 | 1.22 | 1.8061 / 40.92 | element 7 |
| 13 | -40.685 | 10.3 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 10.699 | 5.2 | 1.497 / 81.61 | element 8, asphere |
| 16 | -9.876 | 0.3 | air | asphere |
| 17 | -17.644 | 0.75 | 1.883 / 40.76 | element 9 |
| 18 | 43.893 | 1.92 | 1.6727 / 32.1 | element 10 |
| 19 | -34.846 | d19 | air |  |
| 20 | 24.139 | 3.18 | 1.497 / 81.61 | element 11 |
| 21 | -14.346 | 0.7 | 1.90366 / 31.31 | element 12 |
| 22 | 20.703 | d22 | air |  |
| 23 | 78.738 | 2.44 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -13.952 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.16015E-05 | -4.58545E-08 | -3.84761E-10 | -3.35581E-12 |
| 5 | 0 | 1.33373E-05 | -4.99311E-08 | -5.87507E-10 | 1.02292E-12 |
| 7 | 0 | -5.20765E-04 | -2.71776E-06 | -1.24289E-07 | -1.36863E-08 |
| 15 | -0.134 | -1.02927E-04 | 1.88604E-06 | -3.12601E-08 | -5.20707E-10 |
| 16 | 0 | 2.18544E-04 | 4.30526E-06 | -1.07154E-07 | 6.4745E-10 |
| 23 | 0 | -4.32618E-04 | 2.3811E-05 | -1.34005E-06 | 2.83017E-08 |
| 24 | 0 | -2.89557E-04 | 1.99791E-05 | -1.10217E-06 | 2.2482E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.45 | mm | 0.0218 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 16.62 | mm | 0.0665 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 52.65 | mm | 0.211 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
