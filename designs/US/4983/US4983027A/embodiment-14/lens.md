# Zoom lens, 12 elements, 36.2 to 169.8 mm, f/4.63 to 8.2

- lens: US4983027A/embodiment-14
- source: US4983027A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 169.8
- f_number: 4.63 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system with a high
zoom ratio". It has 12 elements and 7 aspheric surfaces. The focal length is 36.2 to 169.8 mm at
f/4.63 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.63 | not given | 2 | 18.027 | 6.292892 |
| 2 | 77 | not given | not given | 13.158 | 11.016 | 28.297465 |
| 3 | 169.8 | 8.2 | not given | 34.547 | 2.511 | 45.306203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.696 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 38.698 | 3.1 | 1.5168 / 64.2 | element 2 |
| 3 | -430.048 | 0.15 | air |  |
| 4 | 25.615 | 2.8 | 1.5168 / 64.2 | element 3 |
| 5 | 45.867 | d5 | air |  |
| 6 | -47.839 | 1.1 | 1.7725 / 49.77 | element 4 |
| 7 | 10.635 | 0.769 | air |  |
| 8 | 10.846 | 2 | 1.70055 / 27.58 | element 5 |
| 9 | -83.303 | 1 | 1.7725 / 49.77 | element 6 |
| 10 | 30.98 | 2.998 | air | |
| 11 | 69.968 | 1.6 | 1.4914 / 57.82 | element 7, asphere |
| 12 | -22.206 | 0.267 | air | |
| 13 | -81.132 | 1 | 1.84666 / 23.83 | element 8 |
| 14 | 25.136 | 1.528 | air |  |
| 15 | 30.699 | 4 | 1.5168 / 64.2 | element 9 |
| 16 | -9.152 | d16 | air | |
| 17 | -19.378 | 2.2 | 1.4914 / 57.82 | element 10, asphere |
| 18 | -16.169 | 3.001 | air | |
| 19 | -10.946 | 1.5 | 1.7725 / 49.77 | element 11 |
| 20 | 67.858 | 3.5 | 1.75 / 25.14 | element 12 |
| 21 | -72.316 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -4.1683E-04 | -5.0878E-07 | -1.8541E-07 | -2.329E-10 | 2.5902E-12 |
| 17 | 0 | 1.0052E-04 | 1.1213E-08 | 6.68E-09 | -9.1648E-11 | 6.8257E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 77 | mm | 0.308 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 169.8 | mm | 0.679 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
