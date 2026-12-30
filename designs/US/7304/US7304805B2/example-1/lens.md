# Zoom lens, 19 elements, 17.56 to 82.5 mm, f/4.1 to 5.8

- lens: US7304805B2/example-1
- source: US7304805B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.56 to 82.5
- f_number: 4.1 to 5.8
- half_field_deg: 37.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 19 elements and one aspheric surface. The focal length is 17.56 to 82.5
mm at f/4.1 to 5.8, with a half field of 37.9 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.56 | 4.1 | 37.9 | 1.89 | 14.12 | 3.33 | 1.32 | 9.28 | 39.004622 |
| 2 | 24.6 | not given | not given | 7.79 | 10.94 | 2.3 | 3.45 | 7.15 | 42.221908 |
| 3 | 82.5 | 5.8 | 9.4 | 29.18 | 1.5 | 2.83 | 9.24 | 1.36 | 51.324769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.639 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 37.112 | 1.64 | 1.63555 / 22.7 | element 2 |
| 3 | 45.264 | 6.36 | 1.62299 / 58.2 | element 3 |
| 4 | 343.386 | 0.12 | air |  |
| 5 | 39.598 | 5.72 | 1.713 / 53.9 | element 4 |
| 6 | 158.97 | d6 | air |  |
| 7 | 97.473 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 10.269 | 5.12 | air |  |
| 9 | -77.373 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 29.599 | 0.15 | air |  |
| 11 | 16.673 | 3.9 | 1.80518 / 25.4 | element 7 |
| 12 | -42.773 | 0.35 | air |  |
| 13 | -29.375 | 1 | 1.67003 / 47.2 | element 8 |
| 14 | 36.835 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 53.824 | 0.8 | 1.713 / 53.9 | element 9 |
| 17 | 14.156 | 3.31 | 1.48749 / 70.2 | element 10 |
| 18 | -40.833 | 0.15 | air |  |
| 19 | 23.252 | 3.98 | 1.48749 / 70.2 | element 11 |
| 20 | -11.906 | 0.9 | 1.69895 / 30.1 | element 12 |
| 21 | -18.332 | d21 | air |  |
| 22 | -58.279 | 2.12 | 1.80518 / 25.4 | element 13 |
| 23 | -16.947 | 0.8 | 1.744 / 44.8 | element 14 |
| 24 | 89.135 | 4.85 | air |  |
| 25 | -19.882 | 1.2 | 1.60311 / 60.6 | element 15 |
| 26 | -52.937 | d26 | air |  |
| 27 | 72.702 | 6.67 | 1.58313 / 59.4 | element 16 |
| 28 | -21.391 | 0.22 | air | asphere |
| 29 | -189.196 | 4.69 | 1.48749 / 70.2 | element 17 |
| 30 | -19.544 | 2.09 | 1.63555 / 22.7 | element 18 |
| 31 | -13.99 | 1.3 | 1.84666 / 23.9 | element 19 |
| 32 | -38.794 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | -0.254953 | 4.80062E-06 | -5.098044E-09 | -1.819112E-11 | -4.812577E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.56 | mm | 0.0702 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 24.6 | mm | 0.0984 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
