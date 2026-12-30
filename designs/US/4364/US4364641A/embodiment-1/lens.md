# Zoom lens, 12 elements, 21.5 to 34.5 mm

- lens: US4364641A/embodiment-1
- source: US4364641A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.5 to 34.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 12 elements and one
aspheric surface. The focal length is 21.5 to 34.5 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 21.5 | not given | not given | 22.504 | 37.670704 |
| 2 | 34.5 | not given | not given | 0.5 | 51.021198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.839 | 2.4 | 1.79668 / 45.4 | element 1, asphere |
| 2 | 22.425 | 4.8 | air |  |
| 3 | 89.55 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 29.42 | 4 | air |  |
| 5 | 72.95 | 2 | 1.79668 / 45.4 | element 3 |
| 6 | 42.56 | 6 | air |  |
| 7 | 43.6 | 3.8 | 1.72825 / 28.3 | element 4 |
| 8 | -3230 | d8 | air |  |
| 9 | 61.32 | 1.8 | 1.62374 / 47 | element 5 |
| 10 | -80.084 | 3 | air |  |
| 11 | 31.73 | 4.5 | 1.6223 / 53.1 | element 6 |
| 12 | -22.088 | 1 | 1.79668 / 45.4 | element 7 |
| 13 | 40.721 | 0.1 | air |  |
| 14 | 24.05 | 3 | 1.54739 / 53.6 | element 8 |
| 15 | 14.01 | 6.5 | 1.54814 / 45.9 | element 9 |
| 16 | -55.266 | 2 | air |  |
| 17 | -41.17 | 1.5 | 1.80518 / 25.5 | element 10 |
| 18 | 24.62 | 2 | air |  |
| 19 | -330.2 | 3.8 | 1.50137 / 56.5 | element 11 |
| 20 | -20.9 | 0.4 | air |  |
| 21 | -1262.13 | 2.1 | 1.5168 / 64.2 | element 12 |
| 22 | -33.667 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.226E-06 | -3.539E-09 | 2.546E-12 | -3.371E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
