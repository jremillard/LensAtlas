# Zoom lens, 10 elements, 6.62 to 45.68 mm, f/3.33 to 5.09

- lens: US7605987B2/example-6
- source: US7605987B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.68
- f_number: 3.33 to 5.09
- half_field_deg: 33.265 to 4.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 10 elements and 5 aspheric surfaces. The focal length is 6.62 to
45.68 mm at f/3.33 to 5.09. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.33 | 33.265 | 0.52 | 15.98 | 4.62 | 5.19 |
| 2 | 17.25 | 4.29 | 12.65 | 6.32 | 8.04 | 10.07 | 5.9 |
| 3 | 45.68 | 5.09 | 4.85 | 11.33 | 0.86 | 15.39 | 3.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 19.012 | 0.15 | air |  |
| 3 | 16.116 | 3.28 | 1.6935 / 53.21 | element 2 |
| 4 | -48.983 | d4 | air | asphere |
| 5 | -20.896 | 0.1 | 1.52288 / 52.5 | element 3, asphere |
| 6 | -35.22 | 0.75 | 1.83481 / 42.71 | element 4 |
| 7 | 21.537 | 1.44 | air |  |
| 8 | -15.02 | 0.65 | 1.883 / 40.76 | element 5 |
| 9 | 11.701 | 0.7 | air |  |
| 10 | 17.256 | 1.76 | 1.94595 / 17.98 | element 6 |
| 11 | -76.194 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.805 | 2.44 | 1.58913 / 61.28 | element 7, asphere |
| 14 | -23.494 | 0.15 | air | asphere |
| 15 | 6.157 | 1.12 | 1.48749 / 70.23 | element 8 |
| 16 | 7.544 | 0.45 | 2.00069 / 25.46 | element 9 |
| 17 | 3.458 | d17 | air |  |
| 18 | 17.573 | 2.5 | 1.52542 / 55.78 | element 10, asphere |
| 19 | -21.811 | d19 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.09667E-05 | -1.81441E-08 | -7.60813E-10 | 7.49426E-12 | 0 |
| 5 | 0 | 4.66246E-04 | -7.42642E-06 | 1.84217E-07 | -1.81602E-09 | 0 |
| 13 | 0 | -8.38825E-04 | -1.18444E-05 | -2.04327E-06 | 1.1999E-07 | 0 |
| 14 | 0 | 4.65722E-04 | 9.18166E-06 | -2.98004E-06 | 3.08947E-07 | 0 |
| 18 | 0 | 8.45223E-05 | 1.71828E-05 | -1.27264E-06 | 5.17279E-08 | -8.50832E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.25 | mm | 0.069 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 45.68 | mm | 0.183 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
