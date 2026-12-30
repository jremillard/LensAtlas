# Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.86 to 3.4

- lens: US7403345B2/lens-table-1
- source: US7403345B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.86 to 3.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.86 to 3.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.42001 | 1.8604 | not given | 14.77955 | 2.2 | 2.38783 | 3.16783 | 0.50014 |
| 2 | 11.01031 | 2.4534 | not given | 7.26463 | 6.46215 | 2.2723 | 2.3023 | 0.50001 |
| 3 | 18.4896 | 3.404 | not given | 2.92947 | 10.5446 | 3.76136 | 1.6 | 0.49987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.2566 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 13.1877 | 0.4237 | 1.63494 / 23.22 | element 2 |
| 3 | 20.8972 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 8.6234 | 1.8201 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -28.1231 | 0.0791 | air | asphere |
| 7 | 7.0624 | 1.7619 | 1.83481 / 42.71 | element 4, asphere |
| 8 | -462.1726 | 0.4 | 1.8081 / 22.76 | element 5 |
| 9 | 3.9333 | d9 | air |  |
| 10 | -34.2928 | 0.5 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 22.6658 | d11 | air |  |
| 12 | 63.7715 | 1.38 | 1.83481 / 42.71 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.8817 | 0 | 3.6881E-06 | -5.5124E-08 | 0 |
| 3 | -2.9323 | 3.6856E-05 | 5.0066E-06 | -5.9251E-08 | 0 |
| 5 | -1.827 | -3.4535E-04 | -2.1823E-05 | -7.8527E-08 | 0 |
| 6 | -5.3587 | -3.76E-04 | -4.8554E-06 | -2.1415E-07 | 0 |
| 7 | 0.1274 | 8.304E-05 | 1.9928E-05 | 5.0707E-07 | 8.1677E-09 |
| 10 | 57.7596 | -1.7412E-04 | -4.6146E-06 | 1.1872E-06 | 0 |
| 12 | 0 | -4.1049E-04 | 3.1634E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42001 | mm | 0.0257 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 11.01031 | mm | 0.044 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 18.4896 | mm | 0.074 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
