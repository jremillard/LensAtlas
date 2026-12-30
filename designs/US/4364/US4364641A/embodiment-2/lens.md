# Zoom lens, 12 elements, 21.5 to 34.5 mm

- lens: US4364641A/embodiment-2
- source: US4364641A
- example: Embodiment 2, in text.md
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
| 1 | 21.5 | not given | not given | 22.517 | 38.121454 |
| 2 | 34.5 | not given | not given | 0.513 | 51.469316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.25 | 2.4 | 1.79668 / 45.4 | element 1 |
| 2 | 20.945 | 4.35 | air |  |
| 3 | 33.125 | 2 | 1.50137 / 56.5 | element 2, asphere |
| 4 | 21.95 | 4 | air |  |
| 5 | 67.2 | 2 | 1.79668 / 45.4 | element 3 |
| 6 | 27.96 | 6 | air |  |
| 7 | 37.074 | 3.8 | 1.72825 / 28.3 | element 4 |
| 8 | 677.009 | d8 | air |  |
| 9 | 64.66 | 1.8 | 1.67003 / 47.2 | element 5 |
| 10 | -78.003 | 3 | air |  |
| 11 | 29.692 | 4.497 | 1.6223 / 53.1 | element 6 |
| 12 | -22.088 | 1 | 1.79668 / 45.4 | element 7 |
| 13 | 33.203 | 0.1 | air |  |
| 14 | 24.71 | 3 | 1.54739 / 53.6 | element 8 |
| 15 | 14.01 | 6.5 | 1.54814 / 45.9 | element 9 |
| 16 | -46.087 | 2 | air |  |
| 17 | -34.63 | 1.5 | 1.80518 / 25.5 | element 10 |
| 18 | 27.53 | 2 | air |  |
| 19 | -179.709 | 3.8 | 1.50137 / 56.5 | element 11 |
| 20 | -19.92 | 0.4 | air |  |
| 21 | -1000 | 2.1 | 1.51835 / 60.3 | element 12 |
| 22 | -30.653 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.986E-05 | 1.822E-08 | 1.956E-11 | 2.16E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
