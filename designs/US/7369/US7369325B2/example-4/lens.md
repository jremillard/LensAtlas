# Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7

- lens: US7369325B2/example-4
- source: US7369325B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 73
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 6.455 to 73 mm at f/2.8 to 4.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45456 | 2.8 | not given | 1.2377 | 21.60317 | 5.3148 | 4.00252 | 2.884623 |
| 2 | 36 | not given | not given | 28.27772 | 5.45968 | 10.2998 | 7.10437 | 2.884515 |
| 3 | 73 | 4.7 | not given | 32.49665 | 0.92619 | 23.12899 | 2.29346 | 2.88435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.8778 | 1.3 | 1.90366 / 31.31 | element 1 |
| 2 | 38.2532 | 4.3 | 1.49782 / 82.56 | element 2 |
| 3 | -133.435 | 0.1 | air |  |
| 4 | 35.9463 | 3.4 | 1.748099 / 52.3 | element 3 |
| 5 | 267.7891 | d5 | air |  |
| 6 | -70.6402 | 1 | 1.76684 / 46.83 | element 4 |
| 7 | 6.0499 | 2.7 | air | asphere |
| 8 | -19.5115 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 198.7346 | 0.15 | air |  |
| 10 | 17.1991 | 2 | 1.84666 / 23.82 | element 6 |
| 11 | -60.3664 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 13.7985 | 2 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -107.5899 | 0.1 | air |  |
| 15 | 7.3649 | 2.4 | 1.49782 / 82.56 | element 8 |
| 16 | -122.8168 | 1.197 | air |  |
| 17 | 226.237 | 1 | 1.85026 / 32.35 | element 9 |
| 18 | 6.4401 | 1 | air |  |
| 19 | 442.8729 | 1.5 | 1.49782 / 82.56 | element 10 |
| 20 | -12.2788 | d20 | air |  |
| 21 | 12.7102 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 52.8979 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.4183 | -5.7042E-07 | -4.2712E-08 |
| 13 | -2.5666 | -1.0676E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
