# Zoom lens, 7 elements, 6.42 to 18.487 mm, f/2.13 to 3.58

- lens: US7535652B2/embodiment-2
- source: US7535652B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.487
- f_number: 2.13 to 3.58
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.487 mm at f/2.13 to 3.58. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41984 | 2.1308 | not given | 14.7759 | 1.77131 | 2.34515 | 3.98433 | 0.49902 |
| 2 | 11.01046 | 2.6883 | not given | 6.40215 | 3.83488 | 3.70635 | 4.1206 | 0.50111 |
| 3 | 18.48745 | 3.5779 | not given | 1.62729 | 7.44342 | 5.1094 | 4.02033 | 0.50375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.6626 | 0.8 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 13.6376 | 0.3515 | 1.70999 / 15 | element 2 |
| 3 | 23.8797 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 8.4853 | 1.733 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -18.333 | 0.0791 | air | asphere |
| 7 | 8.2088 | 1.5797 | 1.83481 / 42.71 | element 4, asphere |
| 8 | -63.5592 | 0.4 | 1.8081 / 23 | element 5 |
| 9 | 4.3771 | d9 | air |  |
| 10 | -53.5288 | 0.5 | 1.85628 / 20.67 | element 6, asphere |
| 11 | 15.5 | d11 | air |  |
| 12 | 108.2217 | 1.38 | 1.9 / 27 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.5477 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10.2252 | 0 | 3.2236E-06 | -5.3588E-08 | 0 |
| 3 | 3.8529 | 1.8071E-04 | 3.8543E-06 | -6.1982E-08 | 0 |
| 5 | -2.4081 | -4.2584E-04 | -2.8865E-05 | -1.037E-06 | 0 |
| 6 | -5.4692 | -4.0486E-04 | -1.6488E-05 | -6.8729E-07 | 0 |
| 7 | 0.3254 | 1.8098E-04 | 1.9304E-05 | 5.1165E-07 | 4.3288E-08 |
| 10 | 0 | -3.6619E-04 | -1.758E-05 | -1.2817E-07 | 0 |
| 12 | 0 | -2.5932E-04 | 4.3267E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41984 | mm | 0.0257 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11.01046 | mm | 0.044 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 18.48745 | mm | 0.0739 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
