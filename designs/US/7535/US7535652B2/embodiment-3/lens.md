# Zoom lens, 7 elements, 6.42 to 18.49 mm, f/2.31 to 4

- lens: US7535652B2/embodiment-3
- source: US7535652B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 2.31 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/2.31 to 4. The table gives 3 positions.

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
| 1 | 6.41996 | 2.3074 | not given | 13.62838 | 1.84065 | 2.85247 | 3.98922 | 0.50005 |
| 2 | 11.01015 | 2.9164 | not given | 6.55176 | 4.01071 | 3.85195 | 4.31057 | 0.49998 |
| 3 | 18.48954 | 3.9965 | not given | 2.97274 | 7.85352 | 5.22392 | 3.46097 | 0.49996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.4905 | 0.8 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 8.246 | 0.6848 | 1.75 / 15 | element 2 |
| 3 | 15.7873 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 7.8777 | 1.8441 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -15.9558 | 0.0791 | air | asphere |
| 7 | 9.365 | 1.7013 | 1.83481 / 42.71 | element 4, asphere |
| 8 | -14.1273 | 0.4 | 1.8081 / 22.76 | element 5 |
| 9 | 4.5576 | d9 | air |  |
| 10 | -37.4717 | 0.5 | 2 / 25 | element 6, asphere |
| 11 | 15.5 | d11 | air |  |
| 12 | 103.2252 | 1.38 | 1.92 / 22 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.6227 | 0 | 3.3561E-06 | -1.554E-09 | 0 |
| 3 | -0.5547 | -9.9336E-06 | 6.6953E-06 | 9.6741E-08 | 0 |
| 5 | -1.8589 | -3.2115E-04 | -2.1569E-05 | -9.086E-07 | 0 |
| 6 | -8.6329 | -3.5E-04 | -9.1033E-06 | -7.6128E-07 | 0 |
| 7 | 0.1074 | 1.449E-04 | 1.5895E-05 | 7.9815E-07 | 4.1284E-09 |
| 10 | 0 | -4.3432E-04 | -3.9156E-05 | 1.301E-06 | 0 |
| 12 | 0 | -2.1377E-04 | 2.2393E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41996 | mm | 0.0257 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11.01015 | mm | 0.044 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.48954 | mm | 0.074 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
