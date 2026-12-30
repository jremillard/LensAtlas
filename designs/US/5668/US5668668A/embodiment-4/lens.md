# Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88

- lens: US5668668A/embodiment-4
- source: US5668668A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 20.5 to 34
- f_number: 2.88
- half_field_deg: 47.67 to 32.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 14
elements and one aspheric surface. The focal length is 20.5 to 34 mm at f/2.88, with a half field of
47.67 to 32.17 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | 2.88 | 47.675 | 19.64565 | 3.52598 | 1.3 | 9.03027 | 39.076379 |
| 2 | 24 | 2.88 | 42.59 | 13.03788 | 7.52908 | 3.48108 | 6.84919 | 41.680408 |
| 3 | 28 | 2.88 | 37.08 | 7.41693 | 9.88906 | 5.93295 | 4.39732 | 44.940357 |
| 4 | 34 | 2.88 | 32.17 | 1.0609 | 10.32421 | 8.33028 | 2 | 50.858967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9194 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.7365 | 12.6821 | air |  |
| 3 | -82.5205 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 43.4952 | 3.4977 | air |  |
| 5 | -238.6736 | 2.7663 | 1.75692 / 31.6 | element 3 |
| 6 | -83.8838 | 0.2 | air |  |
| 7 | 38.0192 | 3.5274 | 1.75692 / 31.6 | element 4 |
| 8 | 77.9821 | d8 | air |  |
| 9 | 48.0044 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 24.7177 | 9.0251 | 1.5186 / 70 | element 6 |
| 11 | -58.6904 | d11 | air |  |
| 12 | 40.7663 | 2.7567 | 1.713 / 53.9 | element 7 |
| 13 | 118.4476 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -40.4319 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 28.4761 | 3.272 | 1.80518 / 25.4 | element 9 |
| 17 | 189.1119 | d17 | air |  |
| 18 | 57.0051 | 3.7547 | 1.65844 / 50.8 | element 10 |
| 19 | -58.5179 | 1.5 | air |  |
| 20 | 56.2881 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 27.4966 | 1.8584 | air |  |
| 22 | 117.3432 | 2.913 | 1.79668 / 45.4 | element 12 |
| 23 | -113.2325 | 0.2 | air |  |
| 24 | 618.0544 | 5.9171 | 1.6228 / 57 | element 13 |
| 25 | -19.9986 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -51.7194 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.0841E-06 | 7.804E-09 | -1.3893E-11 | 2.1905E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
