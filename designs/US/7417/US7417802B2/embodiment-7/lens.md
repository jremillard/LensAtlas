# Zoom lens, 19 elements, 1 to 7.45 mm, f/1.66 to 2.95

- lens: US7417802B2/embodiment-7
- source: US7417802B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.45
- f_number: 1.66 to 2.95
- half_field_deg: 41.2 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 19 elements and 2 aspheric surfaces. The focal length is 1 to 7.45 mm at f/1.66
to 2.95, with a half field of 41.2 to 6.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d22 | d29 | d34 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 41.2 | 0.29 | 10.79 | 0.77 | 0.93 | 0.160342 |
| 2 | 4.61 | not given | not given | 8.6 | 2.49 | 0.31 | 1.39 | 0.166844 |
| 3 | 7.45 | 2.95 | 6.7 | 10.18 | 0.91 | 0.78 | 0.93 | 0.163318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.646 | 0.93 | 1.712995 / 53.9 | element 1 |
| 2 | 9.256 | 4.79 | air |  |
| 3 | -38.531 | 0.85 | 1.719995 / 50.2 | element 2 |
| 4 | 22.491 | 1.68 | air |  |
| 5 | 97.614 | 2.34 | 1.84666 / 23.9 | element 3 |
| 6 | -19.144 | 4.61 | air |  |
| 7 | 19.465 | 2.8 | 1.603112 / 60.6 | element 4 |
| 8 | -19.465 | 0.35 | air |  |
| 9 | -186.277 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 10.161 | 0.4 | air |  |
| 11 | 13.429 | 1.67 | 1.48749 / 70.2 | element 6 |
| 12 | -1198.396 | 0.06 | air |  |
| 13 | 10.478 | 1.66 | 1.719995 / 50.2 | element 7 |
| 14 | 527.489 | d14 | air |  |
| 15 | 8.123 | 0.29 | 1.882997 / 40.8 | element 8 |
| 16 | 2.73 | 1.12 | air |  |
| 17 | -15.211 | 1.2 | 1.808095 / 22.8 | element 9 |
| 18 | -4.132 | 0.5 | 1.8596 / 40.4 | element 10 |
| 19 | 6.4 | 0.49 | air | asphere |
| 20 | 5.919 | 1.14 | 1.60342 / 38 | element 11 |
| 21 | -5.919 | 0.2 | 1.882997 / 40.8 | element 12 |
| 22 | -10.468 | d22 | air |  |
| 23 | infinity | 0.99 | air | stop |
| 24 | -7.326 | 0.23 | 1.638539 / 55.4 | element 13 |
| 25 | 6.214 | 1.14 | 1.68329 / 31.4 | element 14 |
| 26 | -18.567 | 2.34 | air | asphere |
| 27 | 111.556 | 1.61 | 1.548141 / 45.8 | element 15 |
| 28 | -4.52 | 0.29 | 2.0033 / 28.3 | element 16 |
| 29 | -6.535 | d29 | air |  |
| 30 | 45.509 | 0.82 | 1.638539 / 55.4 | element 17 |
| 31 | -12.261 | 0.06 | air |  |
| 32 | 8.89 | 0.29 | 1.92286 / 18.9 | element 18 |
| 33 | 5.63 | 1.49 | 1.43387 / 95.1 | element 19 |
| 34 | -14.661 | d34 | air |  |
| 35 | infinity | 0.85 | 1.48749 / 70.2 |  |
| 36 | infinity | 0.26 | 1.647689 / 33.8 |  |
| 37 | infinity | 1.75 | air |  |
| 38 | infinity | 5.84 | 1.58913 / 61.2 |  |
| 39 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.319964 | -8.1476E-04 | 3.43387E-05 | 0 |
| 26 | -36.9462 | 5.20021E-04 | 5.10133E-05 | -3.02259E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 4.61 | mm | 0.0184 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 7.45 | mm | 0.0298 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
