# Zoom lens, 17 elements, 29.38 to 131.197 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-3
- source: US5442485A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.38 to 131.197
- f_number: 4.65 to 5.8
- half_field_deg: 36.36 to 9.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
one aspheric surface. The focal length is 29.38 to 131.197 mm at f/4.65 to 5.8, with a half field of
36.36 to 9.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.38 | 4.65 | 36.36 | 0.904 | 17.823 | 14.056 | 4.254 | 41.138313 |
| 2 | 62.549 | 5.1 | 19.08 | 12.679 | 10.215 | 5.871 | 2.808 | 63.965961 |
| 3 | 131.197 | 5.8 | 9.36 | 29.395 | 4.538 | 1 | 1 | 84.26487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.1567 | 1.1 | 1.80518 / 25.43 | element 1 |
| 2 | 84.7808 | 0.875 | air |  |
| 3 | 86.3229 | 6.77 | 1.6583 / 57.33 | element 2 |
| 4 | -266.1219 | 0.12 | air |  |
| 5 | 48.9011 | 5.03 | 1.497 / 81.61 | element 3 |
| 6 | 147.8481 | d6 | air |  |
| 7 | 173.1009 | 1.1 | 1.834 / 37.16 | element 4 |
| 8 | 21.9907 | 5.1848 | air |  |
| 9 | -204.559 | 1.1 | 1.83481 / 42.72 | element 5 |
| 10 | 47.4266 | 0.15 | air |  |
| 11 | 34.798 | 3.85 | 1.84666 / 23.78 | element 6 |
| 12 | -263.9791 | 0.626 | air |  |
| 13 | -147.2674 | 1.1 | 1.713 / 53.84 | element 7 |
| 14 | 99.1773 | d14 | air |  |
| 15 | -18.8414 | 1.1 | 1.58267 / 46.33 | element 8 |
| 16 | 74.7264 | 2.35 | 1.80518 / 25.43 | element 9 |
| 17 | -43.9649 | 1.65 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 93.5083 | 3.09 | 1.618 / 63.38 | element 10 |
| 20 | -76.6339 | 0.12 | air |  |
| 21 | 31.9577 | 5.75 | 1.51823 / 58.96 | element 11 |
| 22 | -38.6803 | 0.415 | air |  |
| 23 | -35.8991 | 1.85 | 1.80518 / 25.43 | element 12 |
| 24 | 253.1831 | d24 | air |  |
| 25 | 39.6199 | 7.6 | 1.51602 / 56.8 | element 13 |
| 26 | -66.0525 | 1.9955 | air |  |
| 27 | 39.811 | 1.25 | 1.83481 / 42.72 | element 14 |
| 28 | 18.8041 | 0.811 | air |  |
| 29 | 23.4837 | 4 | 1.617 / 62.79 | element 15 |
| 30 | -5089.7024 | 0.75 | air |  |
| 31 | -209.405 | 5.6 | 1.56732 / 42.83 | element 16 |
| 32 | -21.3935 | 0.1617 | air |  |
| 33 | -21.3862 | 1.35 | 1.788 / 47.38 | element 17, asphere |
| 34 | 214.7829 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 33 | 0 | -8.3026E-06 | 9.8872E-09 | 7.1973E-12 | -3.7318E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.38 | mm | 0.118 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 62.549 | mm | 0.25 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 131.197 | mm | 0.525 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
