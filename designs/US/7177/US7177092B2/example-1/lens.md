# Zoom lens, 13 elements, 5.91 to 57.59 mm, f/2.8 to 4.2

- lens: US7177092B2/example-1
- source: US7177092B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 57.59
- f_number: 2.8 to 4.2
- half_field_deg: 37.8 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Wide-angle, high-zoom-ratio zoom lens". It has
13 elements and 3 aspheric surfaces. The focal length is 5.91 to 57.59 mm at f/2.8 to 4.2, with a
half field of 37.8 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.91 | 2.8 | 37.8 | 1.2 | 22.56 | 1 | 1.83 | 6.29 |
| 2 | 18.24 | 3.59 | 13.5 | 18.14 | 6.1 | 3.78 | 5.24 | 9.79 |
| 3 | 57.59 | 4.2 | 4.3 | 38.87 | 1 | 7.81 | 10.83 | 5.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.32 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 37.046 | 6 | 1.48749 / 70.23 | element 2 |
| 3 | 253.141 | 0.2 | air |  |
| 4 | 41.496 | 4.5 | 1.497 / 81.54 | element 3 |
| 5 | 177.181 | d5 | air |  |
| 6 | 95.957 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 9.485 | 2.44 | air |  |
| 8 | 35.617 | 0.88 | 1.7725 / 49.6 | element 5 |
| 9 | 9.424 | 2.18 | air |  |
| 10 | 115.923 | 0.88 | 1.48749 / 70.23 | element 6 |
| 11 | 15.753 | 2.85 | 1.80518 / 25.46 | element 7 |
| 12 | -1058.871 | d12 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 16.364 | 2.84 | 1.58313 / 59.46 | element 8, asphere |
| 15 | -79.276 | 4.01 | air |  |
| 16 | 26.464 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 12.209 | 3.12 | 1.497 / 81.54 | element 10 |
| 18 | -15.92 | d18 | air |  |
| 19 | 22.483 | 2.09 | 1.48749 / 70.23 | element 11 |
| 20 | 8.657 | d20 | air |  |
| 21 | 11.234 | 2.7 | 1.58313 / 59.46 | element 12, asphere |
| 22 | -4066.203 | 1.13 | 1.84666 / 23.78 | element 13 |
| 23 | 55.243 | d23 | air |  |
| 24 | infinity | 0.96 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.28 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.64 | air |  |
| 27 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -9.09899E-05 | -2.71551E-07 | -1.02468E-08 |
| 14 | 0 | -1.09972E-04 | 2.07929E-07 | -6.09196E-09 |
| 21 | 0 | -3.43303E-05 | 3.23131E-07 | -7.08478E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 18.24 | mm | 0.073 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 57.59 | mm | 0.23 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
