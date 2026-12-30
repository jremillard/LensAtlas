# Zoom lens, 11 elements, 5.87 to 58.51 mm, f/3.5 to 5.6

- lens: US7417801B2/example-1
- source: US7417801B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.87 to 58.51
- f_number: 3.5 to 5.6
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 11 elements and 5 aspheric surfaces. The focal length is 5.87 to 58.51 mm
at f/3.5 to 5.6, with a half field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.87 | 3.5 | 3 | 0.7 | 15.349 | 4.514 | 6.19 | 1.042463 |
| 2 | 18.76 | 5.06 | not given | 9.66 | 4.613 | 12.961 | 8.06 | 1.051709 |
| 3 | 58.51 | 5.6 | not given | 21.061 | 0.7 | 21.317 | 1.2 | 1.09052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.251 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 14.228 | 0.67 | air |  |
| 3 | 14.872 | 2.94 | 1.7725 / 49.62 | element 2 |
| 4 | 193.405 | d4 | air |  |
| 5 | 21.828 | 0.8 | 1.883 / 40.8 | element 3 |
| 6 | 4.925 | 2.67 | air |  |
| 7 | -15.711 | 0.8 | 1.883 / 40.8 | element 4 |
| 8 | 33.544 | 0.1 | air |  |
| 9 | 12.22 | 1.6 | 1.92286 / 20.88 | element 5 |
| 10 | -702.237 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 9.599 | 1.47 | 1.78472 / 25.72 | element 6 |
| 13 | 37.199 | 0.1 | air |  |
| 14 | 10.889 | 1.8 | 1.8042 / 46.5 | element 7 |
| 15 | -10 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | 11.144 | 1.11 | air |  |
| 17 | 26.135 | 1.24 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 1361.47 | d18 | air | asphere |
| 19 | -8.592 | 1.27 | 1.6028 / 28.3 | element 10, asphere |
| 20 | -52.495 | 0.1 | air | asphere |
| 21 | 19.398 | 2.71 | 1.53048 / 55.72 | element 11 |
| 22 | -9.439 | d22 | air | asphere |
| 23 | infinity | 1.36 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 1.4093928E-03 | 6.4270308E-05 | -1.1160052E-06 |
| 18 | 0 | 2.2759025E-03 | 9.1030103E-05 | 1.0497633E-06 |
| 19 | 0 | -3.787771E-04 | 6.2957213E-05 | -2.4910678E-06 |
| 20 | 0 | -3.08036E-04 | 2.1335756E-05 | -1.1483528E-06 |
| 22 | 0 | 2.2689272E-04 | 1.2150381E-05 | -4.4842741E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.87 | mm | 0.0235 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 18.76 | mm | 0.075 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 58.51 | mm | 0.234 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
